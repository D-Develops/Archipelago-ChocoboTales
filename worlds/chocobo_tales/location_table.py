from typing import NamedTuple, Optional
from .region_enum import RegionName

class LocationData(NamedTuple):
    code: Optional[int]
    region: RegionName

location_table:dict[str, LocationData] = {
    # chocobos 131-150
    "Chubby card": LocationData(131, RegionName.EARLY_FARM),
    "Gazzy card": LocationData(132, RegionName.EARLY_FARM),
    # epilogues 151-200 (rounded up from 198)
    "AC1 under 5 minutes": LocationData(151, RegionName.EARLY_FARM),
    "AC1 battle lv 2": LocationData(152, RegionName.VILLAGE),
    "AC1 battle lv 5 - reward 2": LocationData(153, RegionName.LOWER_VOLCANO),
    # events and items 201 onward
    "AC1 battle lv 1": LocationData(201, RegionName.VILLAGE),
    "Magnifying glass": LocationData(202, RegionName.LOWER_VOLCANO),
    # cards 1-130 (122 + 5 promo cards rounded up)
    "Bomberwall silver": LocationData(9, RegionName.LOWER_VOLCANO),
    "Bomberwall gold": LocationData(10, RegionName.LOWER_VOLCANO),
    "Volcano base ledge card": LocationData(13, RegionName.LOWER_VOLCANO),
    "AC1 damageless": LocationData(27, RegionName.LOWER_VOLCANO),
    "AC1 under 30 seconds": LocationData(29, RegionName.LOWER_VOLCANO),
    "AC1 under 25 seconds": LocationData(31, RegionName.LOWER_VOLCANO),
    "Cactuar rock card": LocationData(33, RegionName.FARM_ROCK),
    "AC1 battle lv 5 - reward 1":LocationData(34, RegionName.LOWER_VOLCANO),
    "Pathway card": LocationData(61, RegionName.VILLAGE),
    "Hayhouse card": LocationData(103, RegionName.EARLY_FARM),
}


def items():
    return location_table