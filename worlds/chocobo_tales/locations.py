from __future__ import annotations
from BaseClasses import ItemClassification, Location
from . import items

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .world import ChocoboTalesWorld

LOCATION_NAME_TO_ID = {
    "dummy loc": 1,
}

class ChocoboTalesLocation(Location):
    game = "Chocobo Tales"

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}

def create_locations(world: ChocoboTalesWorld) -> None:
    create_regular_locations(world)

def create_regular_locations(world:ChocoboTalesWorld) -> None:
    village = world.get_region("Village")

    #dummy location
    village_locations = get_location_names_with_ids(
        ["dummy loc"] #["first", "second", etc]
    )
    village.add_locations(village_locations, ChocoboTalesLocation)