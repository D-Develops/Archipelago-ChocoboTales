from __future__ import annotations
from BaseClasses import Entrance, Region

from .region_enum import RegionName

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

def connect_regions(world:ChocoboTalesWorld) -> None:
    pass
    #village = world.get_region("Village")
    #village.connect(volcano,"Village to volcano")