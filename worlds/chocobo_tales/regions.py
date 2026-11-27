from __future__ import annotations
from BaseClasses import Entrance, Region

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .world import ChocoboTalesWorld

def create_and_connect_regions(world: ChocoboTalesWorld) -> None:
    create_all_regions(world)
    connect_regions(world)

def create_all_regions(world:ChocoboTalesWorld) -> None:
    #define the regions
    village = Region("Village",world.player,world.multiworld)

    # create a list and submit it to the multiworld
    regions = [village] # [village,volcano,etc]
    #or then regions.append(volcano)
    world.multiworld.regions += regions

def connect_regions(world:ChocoboTalesWorld) -> None:
    village = world.get_region("Village")
    #village.connect(volcano,"Village to volcano")