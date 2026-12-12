from __future__ import annotations
from collections.abc import Mapping

from typing import Any, TYPE_CHECKING

from worlds.AutoWorld import World
from . import items, locations, regions, rules
from .region_enum import RegionName
from . import options as chocobo_tales_options
from .consistency import validate_tables
from .item_table import item_table
from .card_table import card_table

class ChocoboTalesWorld(World):
    game = "Chocobo Tales"
    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    options_dataclass = chocobo_tales_options.ChocoboTalesOptions
    options: chocobo_tales_options.ChocoboTalesOptions

    origin_region_name = RegionName.EARLY_FARM

    def __init__(self, multiworld, player):
        super().__init__(multiworld, player)
        self.pack_to_card: dict[int, int] = {}
        validate_tables()

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_locations(self)

    def create_rules(self) -> None:
        rules.set_rules(self)

    def generate_early(self) -> None:
        self._assign_cards_to_packs()

    def create_items(self) -> None:
        items.create_all_items(self)

    def create_item(self, name:str) -> items.ChocoboTalesItem:
        return items.create_item(self,name)

    def get_filler_item_name(self) -> str:
        return items.get_filler_item_name(self)

    def fill_slots(self) -> Mapping[str, Any]:
        return self.options.as_dict(

        )

    def fill_slot_data(self) -> dict:
        return {"pack_to_card": self.pack_to_card}

    def _assign_cards_to_packs(self):
        available_cards = list(card_table.values())
        self.random.shuffle(available_cards)
        # get cards from item_table, basically a list of 1, 2, 3, ..., 122
        card_codes = sorted(
            item.code for item in item_table.values()
            if item.code < 130
        )
        # check that we have enough cards
        if len(available_cards) < len(card_codes):
            raise ValueError(
                f"Not enough cards ({len(available_cards)}) for card packs ({len(card_codes)})"
            )
        # assign the cards
        for code in card_codes:
            popped_card = available_cards.pop()
            missing_id = None
            if popped_card.requirements is not None:
                # check each requirement
                for req_id in popped_card.requirements:
                    # if one is not in the list already
                    if req_id not in self.pack_to_card:
                        missing_id = req_id
                        break
                if missing_id is not None:
                    self.pack_to_card[code] = missing_id
                    # insert the card back into the available_cards list instead of the other
                    for card in available_cards:
                        if card.id is missing_id:
                            card.id = popped_card.id
                            break
                else:
                    #all requirements where satisfied
                    self.pack_to_card[code] = popped_card.id