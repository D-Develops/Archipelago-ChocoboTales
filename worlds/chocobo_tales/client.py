from typing import List

from worlds import _bizhawk as bizhawk
from worlds._bizhawk.client import BizHawkClient
from worlds._bizhawk.context import BizHawkClientContext
from CommonClient import logger

from NetUtils import ClientStatus

from .item_table import item_table, ItemData
from .location_table import location_table, LocationData
from .card_table import card_table, CardData

LOCATION_BY_ID: dict[int, LocationData] = {
    loc.code: loc
    for loc in location_table.values()
    if loc.code is not None
}

ITEM_BY_ID: dict[int, ItemData] = {
    item.code: item for item in item_table.values() if item.code is not None
}

CARD_BY_ID: dict[int, CardData] = {
    card.code: card for card in card_table.values() if card.code is not None
}

class ChocoboTalesClient(BizHawkClient):
    game = "Chocobo Tales"
    system = "NDS"

    def __init__(self) -> None:
        super().__init__()
        self.items_received_index = 0
        self.locally_sent: set[int] = set()
        self.pending_suppress_items: dict[int, int] = {}
        self.pending_suppress_cards: dict[int, int] = {}
        self.suppress_timeout = 300 #around 5 minutes assuming 1 tick/second
        self.pack_to_card: dict[int, int] = {}
        self.trainer_deck_granted = False
        self.granted_cards: set[int] = set()
        self.queued_cards_to_grant: set[int] = set()

    async def validate_rom(self, ctx: "BizHawkClientContext") -> bool:
        ctx.game = self.game
        ctx.items_handling = 0b111 # remote item handling or 0b001
        ctx.want_slot_data = True
        return True

    async def game_watcher(self, ctx: "BizHawkClientContext") -> None:
        if ctx.server is None or ctx.slot is None:
            return
        if not self.pack_to_card and ctx.slot_data:
            self.pack_to_card = {int(k): int(v) for k, v in ctx.slot_data["pack_to_card"].items()}
            logger.info(f"Loaded pack-to-card mapping for {len(self.pack_to_card)} packs.")
        try:
            await self._process_location_check(ctx)
            await self._process_pending_suppression(ctx)
            await self._process_received_items(ctx)
        except bizhawk.RequestFailedError:
            # it is normal to get here when emulator is not available for any reason
            return

    async def _process_location_check(self, ctx):
        # check for new locations to send
        for loc_id, loc_data in LOCATION_BY_ID.items():
            # if we checked the item already skip it else read the data
            if loc_id not in ctx.checked_locations and loc_id not in self.locally_sent:
                data = await bizhawk.read(ctx.bizhawk_ctx, [(loc_data.address, 1, "Main RAM")])
                # has location been checked? compare to mask bitwise
                if data[0][0] & loc_data.mask:
                    # send the message
                    await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [loc_id]}])
                    self.locally_sent.add(loc_id)
                    logger.info(f"Location {loc_id} checked")
                    await self._mark_items_for_deletion(ctx, loc_data)

    async def _mark_items_for_deletion(self, ctx, loc_data: LocationData):
        if loc_data.code == location_table["Dueler X - beginner deck"].code:
            # if trainer deck already granted, reinstate it since the beginner deck check unflags it
            if self.trainer_deck_granted:
                await bizhawk.write(ctx.bizhawk_ctx, [(loc_data.address, [0x10], "Main RAM")])
            else:
                await bizhawk.write(ctx.bizhawk_ctx, [(loc_data.address, [0x00], "Main RAM")])
        elif loc_data.native_item in card_table: # a card
            card_code = card_table[loc_data.native_item].code
            if card_code not in self.granted_cards:
                self.pending_suppress_cards[card_code] = self.suppress_timeout
                logger.info(f"Card {loc_data.native_item} (ID {card_code}) marked for suppression")
        elif loc_data.native_item is not None:
            code = item_table[loc_data.native_item].code
            if code not in {i.item for i in ctx.items_received}:
                self.pending_suppress_items[code] = self.suppress_timeout
                logger.info(f"Item {loc_data.native_item} (ID {code}) marked for suppression")

    async def _process_received_items(self, ctx):
        # check whether there are new received items
        if len(ctx.items_received) > self.items_received_index:
            for item in ctx.items_received[self.items_received_index:]:
                await self.give_item(ctx, item.item)
                if item.item < 130: # i.e. a card:
                    card_code = self.pack_to_card.get(item.item)
                    if self.pending_suppress_cards.pop(card_code, None) is not None:
                        logger.info(f"Removed received card {card_code} from suppression")
                else:
                    if self.pending_suppress_items.pop(item.item, None) is not None:
                        logger.info(f"Removed received item {item.item} from suppression")
            self.items_received_index = len(ctx.items_received)

    async def give_item(self, ctx: BizHawkClientContext, item_id: int) -> None:
        item = ITEM_BY_ID[item_id]
        if item_id < 130: # i.e. a card by design
            card_index = self.pack_to_card[item.code]
            card_data = CARD_BY_ID[card_index]
            #check if already granted through requirements
            if card_index in self.granted_cards:
                #discard it and grant a queued one instead
                card_data = CARD_BY_ID[self.queued_cards_to_grant.pop()]
            #check if there are requirements
            elif card_data.requirements is not None:
                missing_id = None
                for req_id in card_data.requirements:
                    # if one is not in the list already
                    if req_id not in self.granted_cards:
                        missing_id = req_id
                        break
                if missing_id is not None:
                    # queue the received card for when later we receive the requirement
                    self.queued_cards_to_grant.add(card_index)
                    # grant the missing requirement
                    card_data = CARD_BY_ID[missing_id]
            #whatever happened, grant the selected card
            await self.grant_card(ctx, card_data)

        if item.code == location_table["Trainer Deck"].code:
            self.trainer_deck_granted = True

        if item.address is None:
            logger.info(f"No memory write defined for item {item_id}")
        else:
            await self.write_memory(ctx, item.address, item.mask)
            logger.info(f"Item {item_id} given")

    async def grant_card(self, ctx: BizHawkClientContext, card) -> None:
        self.granted_cards.add(card.code)
        await self.write_memory(ctx, card.address, card.mask)
        logger.info(f"Card {card.code} given")

    async def write_memory(self, ctx, address, new_mask):
        # copy the mask already present and OR it to new mask
        current = (await bizhawk.read(ctx.bizhawk_ctx, [(address, 1, "Main RAM")]))[0][0]
        new_value = current | new_mask
        await bizhawk.write(ctx.bizhawk_ctx, [(address, [new_value], "Main RAM")])

    async def _suppress_scan(self, ctx, pending: dict[int, int], table, name:str):
        # scan for pending suppress
        if pending:
            # build the list of codes to suppress
            codes = [c for c in pending
                        if table.get(c) is not None #if the key exists
                        and table[c].address is not None #if the item has an address
                    ]
            if codes:
                results = await bizhawk.read(
                    ctx.bizhawk_ctx,
                    [(table[c].address, 1, "Main RAM") for c in codes]
                )
                # go through the results and suppress all set flags
                for code, data in zip(codes, results):
                    if data[0] & table[code].mask:
                        new_value = data[0] & ~table[code].mask
                        await bizhawk.write(
                            ctx.bizhawk_ctx,
                            [(table[code].address, [new_value], "Main RAM")]
                        )
                        pending.pop(code, None)
                        logger.info(f"Suppressed native item {code}")
                    else:
                        # decrease the timeout
                        pending[code] -= 1
                        if pending[code] <= 0:
                            pending.pop(code, None)
                            logger.info(f"Timeout waiting for native item {code}")

    async def _process_pending_suppression(self, ctx):
        await self._suppress_scan(ctx, self.pending_suppress_items, ITEM_BY_ID, "item")
        await self._suppress_scan(ctx, self.pending_suppress_cards, CARD_BY_ID, "card")

if __name__ == "__main__":
    from .consistency import validate_tables
    validate_tables()
    from worlds._bizhawk.context import launch
    launch()