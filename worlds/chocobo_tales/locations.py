from __future__ import annotations
from BaseClasses import ItemClassification, Location
from . import items
from .location_table import location_table

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .world import ChocoboTalesWorld

print("location_table is a", type(location_table), "with", len(location_table), "entries")
LOCATION_NAME_TO_ID = {name: data.code for name, data in location_table.items()}

class ChocoboTalesLocation(Location):
    game = "Chocobo Tales"

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}

def create_locations(world: ChocoboTalesWorld) -> None:
    create_regular_locations(world)

def create_regular_locations(world:ChocoboTalesWorld) -> None:
    for name, data in location_table.items():
        region = world.get_region(data.region)
        location = ChocoboTalesLocation(world.player, name, data.code, region)
        region.locations.append(location)
