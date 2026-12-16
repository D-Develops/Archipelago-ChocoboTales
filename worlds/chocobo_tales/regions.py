from __future__ import annotations
from BaseClasses import Entrance, Region, Location, ItemClassification
from .items import ChocoboTalesItem

from .region_enum import RegionName, region_exits_table, entrance_name

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .world import ChocoboTalesWorld

def create_and_connect_regions(world: ChocoboTalesWorld) -> None:
    create_all_regions(world)
    connect_regions(world)

def create_all_regions(world:ChocoboTalesWorld) -> None:
    #define the regions
    regions = {
        r : Region(r.value, world.player, world.multiworld)
        for r in RegionName
    }
    # submit it to the multiworld as a list
    world.multiworld.regions += regions.values()
    define_goal(world)

def define_goal(world):
    victory_region = world.get_region(RegionName.VOLCANO_BOSS)
    # create goal event
    victory_location = Location(
        world.player,
        "Defeat the Final Boss",
        None,
        world.get_region(RegionName.VOLCANO_BOSS)
    )
    if victory_location not in victory_region.locations:
        victory_region.locations.append(victory_location)
    #place the event item in the victory location
    victory_item = ChocoboTalesItem(
        "Victory",
        ItemClassification.progression,
        None,
        world.player
    )
    victory_location.place_locked_item(victory_item)


def connect_regions(world:ChocoboTalesWorld) -> None:
    for origin_name, exits in region_exits_table.items():
            origin = world.get_region(origin_name)
            for ex in exits:
                origin.connect(
                    world.get_region(ex.destination),
                    entrance_name(origin_name, ex.destination),
                )