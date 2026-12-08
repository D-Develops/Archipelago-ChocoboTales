from __future__ import annotations
from collections.abc import Mapping

from typing import Any, TYPE_CHECKING

from worlds.AutoWorld import World
from . import items, locations, regions, rules
from .region_enum import RegionName
from . import options as chocobo_tales_options
from .consistency import validate_tables

class ChocoboTalesWorld(World):
    game = "Chocobo Tales"
    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    options_dataclass = chocobo_tales_options.ChocoboTalesOptions
    options: chocobo_tales_options.ChocoboTalesOptions

    origin_region_name = RegionName.EARLY_FARM

    def __init__(self, multiworld, player):
        super().__init__(multiworld, player)
        validate_tables()

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_locations(self)

    def create_rules(self) -> None:
        rules.set_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    def create_item(self, name:str) -> items.ChocoboTalesItem:
        return items.create_item(self,name)

    def get_filler_item_name(self) -> str:
        return items.get_filler_item_name(self)

    def fill_slots(self) -> Mapping[str, Any]:
        return self.options.as_dict(

        )