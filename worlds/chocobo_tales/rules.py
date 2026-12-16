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
    set_completion_condition(world)

def set_entrance_rules(world: ChocoboTalesWorld) -> None:
    for origin, exits in region_exits_table.items():
        for ex in exits:
            if ex.rule is not None:
                entrance = world.multiworld.get_entrance(
                    entrance_name(origin, ex.destination),
                    world.player)
                world.set_rule(entrance, ex.rule)

def set_excluded_locations(world: ChocoboTalesWorld) -> None:
    for location_name in location_table:
        if location_table[location_name].excluded_from_progression:
            world.get_location(location_name).progress_type = LocationProgressType.EXCLUDED

def set_completion_condition(world: ChocoboTalesWorld) -> None:
    world.multiworld.completion_condition[world.player] = lambda state: state.has("Victory", world.player)