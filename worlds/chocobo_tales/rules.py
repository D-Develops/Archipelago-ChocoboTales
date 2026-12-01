from __future__ import annotations
from rule_builder.rules import Has, HasAll, Rule

from .region_enum import RegionName, entrance_name

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .world import ChocoboTalesWorld

def set_rules(world: ChocoboTalesWorld) -> None:
    set_entrance_rules(world)
    #set_completion_condition

def set_entrance_rules(world: ChocoboTalesWorld) -> None:
    farm_to_village = entrance_name(RegionName.EARLY_FARM, RegionName.VILLAGE)
    can_leave_farm = Has("Gazzy")
    world.set_rule(farm_to_village, can_leave_farm)

    village_to_volcano = entrance_name(RegionName.VILLAGE, RegionName.LOWER_VOLCANO)
    can_access_volcano = Has("Meat")
    world.set_rule(village_to_volcano, can_access_volcano)

    village_to_farm_rock = entrance_name(RegionName.VILLAGE, RegionName.FARM_ROCK)
    can_access_rock = Has("AC1 Epilogue 3")
    world.set_rule(village_to_farm_rock, can_access_rock)

#def set_completion_condition(world: ChocoboTalesWorld) -> None:
