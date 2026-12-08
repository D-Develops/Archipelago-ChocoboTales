from typing import NamedTuple, NewType, Optional
from .region_enum import RegionName

Address = NewType("Address", int)
Mask = NewType("Mask", int)

class LocationData(NamedTuple):
    code: Optional[int]
    region: RegionName
    address: Optional[Address] = None
    mask: Optional[Mask] = None

location_table:dict[str, LocationData] = {
    # early game overworld
        #"Chubby card": LocationData(1, RegionName.EARLY_FARM),
        #"Gazzy card": LocationData(2, RegionName.EARLY_FARM),
    "Pathway card": LocationData(1, RegionName.VILLAGE),
    "Hayhouse card": LocationData(2, RegionName.EARLY_FARM, 0x020a361b, 0x01),
    "Cactuar rock card": LocationData(3, RegionName.FARM_ROCK, 0x020a3613, 0x10),
    # AC1
        #"AC1 under 5 minutes": LocationData(6, RegionName.EARLY_FARM),
    "AC1 under 5 minutes (reward 1)": LocationData(4, RegionName.EARLY_FARM, 0x020a36fa, 0x02),
        #"AC1 battle lv 1": LocationData(8, RegionName.VILLAGE),
    "AC1 battle lv 2 (reward 1)": LocationData(5, RegionName.VILLAGE, 0x020a36f9, 0x80),
    "AC1 battle lv 2 (reward 2)": LocationData(6, RegionName.VILLAGE, 0x020a36f9, 0x80),
    "AC1 damageless": LocationData(7, RegionName.LOWER_VOLCANO, 0x020a36f9, 0x08),
    "AC1 under 30 seconds": LocationData(8, RegionName.LOWER_VOLCANO, 0x020a36f9, 0x20),
    "AC1 under 25 seconds": LocationData(9, RegionName.LOWER_VOLCANO, 0x020a36f9, 0x10),
    "AC1 battle lv 5 (reward 1)": LocationData(10, RegionName.LOWER_VOLCANO, 0x020a36f9, 0x40),
    "AC1 battle lv 5 (reward 2)": LocationData(11, RegionName.LOWER_VOLCANO, 0x020a36f9, 0x40),
    "AC1 battle lv 5 (reward 3)": LocationData(12, RegionName.LOWER_VOLCANO, 0x020a36f9, 0x40),
    # lower volcano
    "Magnifying glass": LocationData(13, RegionName.LOWER_VOLCANO, 0x020a3601, 0x02),
    "Bomberwall silver": LocationData(14, RegionName.LOWER_VOLCANO, 0x020a360e, 0x40),
    "Bomberwall gold": LocationData(15, RegionName.LOWER_VOLCANO, 0x020a360e, 0x10),
    "Volcano base ledge card": LocationData(16, RegionName.LOWER_VOLCANO, 0x020a360e, 0x04),

}