from typing import NamedTuple, NewType, Optional
from .region_enum import RegionName

Address = NewType("Address", int)
Mask = NewType("Mask", int)

class LocationData(NamedTuple):
    code: Optional[int]
    region: RegionName
    address: Optional[Address] = None
    mask: Optional[Mask] = None
    native_item: Optional[str] = None
    excluded_from_progression: Optional[bool] = False

location_table:dict[str, LocationData] = {
    # cards
    "Pathway card": LocationData(61, RegionName.VILLAGE, 0x0a3610, 0x04, "061 Mist Dragon"),
    "Hayhouse card": LocationData(103, RegionName.EARLY_FARM, 0x0a361b, 0x01, "103 Bahamut"),
    "Cactuar rock card": LocationData(33, RegionName.FARM_ROCK, 0x0a3613, 0x40, "033 Cactuar"),
    "AC1 damageless": LocationData(27, RegionName.LOWER_VOLCANO, 0x0a36f9, 0x08, "027 Adamantoise"),
    "AC1 under 30 seconds": LocationData(29, RegionName.LOWER_VOLCANO, 0x0a36f9, 0x20, "029 Adamantoise"),
    "AC1 under 25 seconds": LocationData(31, RegionName.LOWER_VOLCANO, 0x0a36f9, 0x10, "031 Cactuar"),
    "AC1 battle lv5 - reward": LocationData(34, RegionName.LOWER_VOLCANO, 0x0a36f9, 0x40, "034 Cactuar"),
    "Bomberwall silver": LocationData(9, RegionName.LOWER_VOLCANO, 0x0a360e, 0x40, "009 Bomb"),
    "Bomberwall gold": LocationData(10, RegionName.LOWER_VOLCANO, 0x0a360e, 0x10, "010 Bomb", True),
    "Volcano base ledge card": LocationData(13, RegionName.LOWER_VOLCANO, 0x0a360e, 0x04, "013 Lamia"),
    "Cliffhanger silver": LocationData(25, RegionName.MIDDLE_VOLCANO, 0x0a373f, 0x20, "025 Adamantoise"),
    "Cliffhanger gold": LocationData(26, RegionName.MIDDLE_VOLCANO, 0x0a373f, 0x10, "026 Adamantoise", True),
    "Volcano lava island card": LocationData(32, RegionName.VOLCANO_LAVA_ISLAND, 0x0a3613, 0x80, "032 Cactuar"),
    "Slide card": LocationData(108, RegionName.VILLAGE_OUTSKIRTS, 0x0a361a, 0x20, "108 Bahamut"),
    "Bubble bounce silver": LocationData(70, RegionName.VILLAGE_OUTSKIRTS, 0x0a3617, 0x04, "070 Bismarck"),
    "Bubble bounce gold": LocationData(71, RegionName.VILLAGE_OUTSKIRTS, 0x0a3617, 0x01, "071 Bismarck", True),
    "Beach card": LocationData(14, RegionName.VILLAGE_OUTSKIRTS, 0x0a360e, 0x02, "014 Lamia"),
    "LL1 battle lv5 - secret 4": LocationData(43, RegionName.LL1_BATTLE_LV4, 0x0a370b, 0x01, "043 Titan"),
    "LL1 trial - secret 5": LocationData(7, RegionName.LL1_TRIAL, 0x0a370a, 0x80, "007 Bomb"),
    "LL1 trial - secret 7": LocationData(8, RegionName.LL1_TRIAL, 0x0a370a, 0x20, "008 Bomb"),
    "Dueler X - card 1": LocationData(114, RegionName.VOLCANO_CAVE, 0x0a3619, 0x20, "114 Goblin"),
    "Dueler X - card 2": LocationData(116, RegionName.VOLCANO_CAVE, 0x0a3619, 0x20, "116 Goblin"),
    "Dueler X - card 3": LocationData(117, RegionName.VOLCANO_CAVE, 0x0a3619, 0x20, "117 Goblin"),
    "Behemoth - card reward": LocationData(91, RegionName.VOLCANO_LAVA_LAKE, 0x0a3614, 0x10, "091 Iron Giant"),
    "Blazing blocks silver": LocationData(1, RegionName.VOLCANO_LAVA_LAKE, 0x0a360F, 0x40, "001 Ifrit"),
    "Blazing blocks gold": LocationData(2, RegionName.VOLCANO_LAVA_LAKE, 0x0a360F, 0x2, "002 Ifrit", True),
    "Blowgun blitz silver": LocationData(15, RegionName.GELP_HOUSE, 0x0a360e, 0x01, "015 Lamia"),
    "Blowgun blitz gold": LocationData(16, RegionName.GELP_HOUSE, 0x0a360d, 0x20, "016 Lamia", True),
    "Job juggler silver": LocationData(17, RegionName.GELP_HOUSE, 0x0a360d, 0x80, "017 Lamia"),
    "Job juggler gold": LocationData(18, RegionName.GELP_HOUSE, 0x0a360d, 0x60, "018 Lamia", True),
    "UC1 - secret 5": LocationData(19, RegionName.VOLCANO_LAVA_LAKE, 0x0a3712, 0x80, "019 Phoenix"),
    "Mole hole card": LocationData(62, RegionName.MOLE_HOLE, 0x0a3610, 0x02, "062 Mist Dragon"),
    "Chubby cake card": LocationData(99, RegionName.CHUBBY_CAKE, 0x0a361b, 0x20, "099 Odin"),
    "Silly scribbles silver": LocationData(45, RegionName.SCRIBBLES, 0x0a3612, 0x04, "045 Titan"),
    "Silly scribbles gold": LocationData(46, RegionName.SCRIBBLES, 0x0a3611, 0x80, "046 Titan", True),
    "Carbuncle - Volcano": LocationData(73, RegionName.VOLCANO_CARBUNCLE, 0x0a3616, 0x40, "073 Carbuncle"),
    "Cheese chase silver": LocationData(35, RegionName.CHEESE, 0x0a3613, 0x20, "035 Cactuar"),
    "Cheese chase gold": LocationData(36, RegionName.CHEESE, 0x0a3613, 0x08, "036 Cactuar", True),
    "UC1 - secret 7": LocationData(20, RegionName.VOLCANO_LAVA_LAKE, 0x0a3712, 0x20, "020 Phoenix"),
    "UC2 - secret 6": LocationData(21, RegionName.VOLCANO_SUMMIT, 0x0a3716, 0x40, "021 Phoenix"),
    "UC2 - secret 7": LocationData(23, RegionName.VOLCANO_SUMMIT, 0x0a3716, 0x20, "023 Phoenix"),

    # chocobos ids 131-200
    "LL1 battle lv4 - secret 3": LocationData(134, RegionName.LL1_BATTLE_LV4, 0x0a370b, 0x02, "Yelro"),
    "UC1 battle lv4 - dolly": LocationData(135, RegionName.UC1_BATTLE_LV4, 0x0a3713, 0x02, "Dolly"),
    "UC2 battle lv2 - secret 2": LocationData(136, RegionName.UC2_BATTLE_LV2, 0x0a3717, 0x04, "Belle"),

    # books miracles and unlocks ids 201-400
    #"AC1 battle lv2 - miracle 2": LocationData(201, RegionName.VILLAGE, 0x0a36f9, 0x80, "AC1 miracle 2"),
    #"AC1 battle lv5 - miracle 3": LocationData(202, RegionName.LOWER_VOLCANO, 0x0a36f9, 0x40, "AC1 miracle 3"),
    #"LL1 battle lv1 - miracle 1": LocationData(203, RegionName.LOWER_VOLCANO, 0x0a370b, 0x08, "LL1 miracle 1"),
    #"LL1 battle lv2 - miracle 2": LocationData(204, RegionName.LL1_BATTLE_LV2, 0x0a370b, 0x04, "LL1 miracle 2"),
    #"LL1 trial - secret 6": LocationData(205, RegionName.LL1_TRIAL, 0x0a370a, 0x40, "LL1 miracle 3"),
    "LL1 battle lv1 - unlock lv2": LocationData(206, RegionName.LOWER_VOLCANO, 0x0a370b, 0x08, "LL1 battle lv2 access"),
    "LL1 battle lv2 - unlock lv4": LocationData(207, RegionName.LL1_BATTLE_LV2, 0x0a370b, 0x04, "LL1 battle lv4 access"),
    "LL1 battle lv2 - unlock trial": LocationData(208, RegionName.LL1_BATTLE_LV2, 0x0a370b, 0x04, "LL1 trial access"),
    "LL1 battle lv4 - unlock lv5": LocationData(209, RegionName.LL1_BATTLE_LV4, 0x0a370b, 0x02, "LL1 battle lv5 access"),
    #"UC1 battle lv3 - miracle 1": LocationData(210, RegionName.UC1_BATTLE_LV3, 0x0a3713, 0x04, "UC1 miracle 1"),
    #"UC1 battle lv5 - miracle 2": LocationData(211, RegionName.UC1_BATTLE_LV5, 0x0a3713, 0x01, "UC1 miracle 2"),
    #"UC1 - miracle 3": LocationData(212, RegionName.VOLCANO_LAVA_LAKE, 0x0a3712, 0x40, "UC1 miracle 3"),
    "UC1 - lv3 access": LocationData(213, RegionName.VOLCANO_LAVA_LAKE, 0x0a3713, 0x08, "UC1 battle lv3 access"),
    "UC1 battle lv3 - secret 2": LocationData(214, RegionName.UC1_BATTLE_LV3, 0x0a3713, 0x04, "UC1 battle lv4 access"),
    "UC1 battle lv4 - lv5 access": LocationData(215, RegionName.UC1_BATTLE_LV4, 0x0a3713, 0x02, "UC1 battle lv5 access"),
    #"UC2 battle lv3 - miracle 1": LocationData(216, RegionName.UC2_BATTLE_LV3, 0x0a3717, 0x02, "UC2 miracle 1"),
    #"UC2 battle lv5 - secret 5": LocationData(217, RegionName.UC2_BATTLE_LV5, 0x0a3716, 0x80, "UC2 miracle 2"),
    #"UC2 battle lv4 - secret 4": LocationData(218, RegionName.UC2_BATTLE_LV4, 0x0a3717, 0x01, "UC2 miracle 3"),
    "UC2 - secret 1 (1)": LocationData(219, RegionName.VOLCANO_SUMMIT, 0x0a3717, 0x08, "UC2 battle lv2 access"),
    "UC2 - secret 1 (2)": LocationData(220, RegionName.VOLCANO_SUMMIT, 0x0a3717, 0x08, "UC2 battle lv3 access"),
    "UC2 battle lv3 - unlock lv4": LocationData(221, RegionName.UC1_BATTLE_LV3, 0x0a3717, 0x02, "UC2 battle lv4 access"),
    "UC2 battle lv3 - unlock lv5": LocationData(222, RegionName.UC1_BATTLE_LV3, 0x0a3717, 0x02, "UC2 battle lv5 access"),

    # items and events ids 401-onward
    "Magnifying glass": LocationData(401, RegionName.LOWER_VOLCANO, 0x0a3601, 0x02, "Magnifying glass"),
    "Dueler X - beginner deck": LocationData(402, RegionName.VOLCANO_CAVE, 0x0a3678, 0x08), #this is the actual deck item address
    "Dueler X - trainer deck": LocationData(403, RegionName.VOLCANO_LAVA_LAKE, 0x0a3664, 0x01, "Trainer Deck"),
    "Bebuzzu volcano": LocationData(404, RegionName.VOLCANO_BOSS, 0x0a3600, 0x01, "Fire crystal"),
}