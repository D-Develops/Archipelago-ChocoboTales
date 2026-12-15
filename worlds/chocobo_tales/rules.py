from __future__ import annotations

from BaseClasses import LocationProgressType
from .region_enum import entrance_name, region_exits_table
from .location_table import location_table

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .world import ChocoboTalesWorld

def set_rules(world: ChocoboTalesWorld) -> None:
    set_entrance_rules(world)
    set_excluded_locations(world)
    #set_completion_condition

def set_entrance_rules(world: ChocoboTalesWorld) -> None:
    for origin, exits in region_exits_table.items():
        for ex in exits:
            if ex.rule is not None:
                world.set_rule(entrance_name(origin, ex.destination), ex.rule)

def set_excluded_locations(world: ChocoboTalesWorld) -> None:
    for location in location_table.values():
        if location.excluded_from_progression:
            world.get_location().progress_type = LocationProgressType.EXCLUDED

#def set_completion_condition(world: ChocoboTalesWorld) -> None:
