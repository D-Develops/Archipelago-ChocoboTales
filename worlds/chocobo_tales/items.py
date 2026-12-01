from __future__ import annotations
from BaseClasses import Item, ItemClassification

from .item_table import item_table

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .world import ChocoboTalesWorld

print("item_table is a", type(item_table), "with", len(item_table), "entries")
ITEM_NAME_TO_ID = {name: data.code for name, data in item_table.items()}

DEFAULT_ITEM_CLASSIFICATIONS = {name: data.classification for name, data in item_table.items()}

class ChocoboTalesItem(Item):
    game = "Chocobo Tales"

def create_all_items(world: ChocoboTalesWorld) -> None:
    # create
    itempool: list[ChocoboTalesItem] = []
    for item_name in ITEM_NAME_TO_ID:
        itempool.append(world.create_item(item_name))

    # add filler if necessary
    # number_of_items = len(itempool)
    # number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    # number_of_fillers_required = number_of_unfilled_locations - number_of_items
    # itempool += [world.create_filler() for _ in range(number_of_fillers_required)]

    # commit the pool
    world.multiworld.itempool += itempool

def create_item(world: ChocoboTalesWorld, name:str) -> ChocoboTalesItem:
    return ChocoboTalesItem(name, DEFAULT_ITEM_CLASSIFICATIONS[name], ITEM_NAME_TO_ID[name], world.player)

def get_filler_item_name(world: ChocoboTalesWorld) -> str:
    return "Nothing"