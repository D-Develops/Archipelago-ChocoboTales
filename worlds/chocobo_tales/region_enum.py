from enum import Enum, StrEnum
from typing import NamedTuple, Optional

class RegionName(StrEnum):
    EARLY_FARM = "Early Farm"
    VILLAGE = "Village"
    LOWER_VOLCANO = "Lower Volcano"
    FARM_ROCK = "Farm Rock"

region_exits_table: dict[RegionName, list[RegionName]] = {
    RegionName.EARLY_FARM: [RegionName.VILLAGE],
    RegionName.VILLAGE: [RegionName.FARM_ROCK, RegionName.LOWER_VOLCANO],
}