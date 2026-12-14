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

location_table:dict[str, LocationData] = {
    # early game overworld
    "Pathway card": LocationData(1, RegionName.VILLAGE, 0x0a3610, 0x04, "061 Mist Dragon"),
    "Hayhouse card": LocationData(2, RegionName.EARLY_FARM, 0x0a361b, 0x01, "103 Bahamut"),
    "Cactuar rock card": LocationData(3, RegionName.FARM_ROCK, 0x0a3613, 0x40, "033 Cactuar"),
    # AC1
        #"AC1 under 5 minutes - epilogue 1": LocationData(4, RegionName.EARLY_FARM, 0x0a36fa, 0x02, "AC1 epilogue 1"),
        #"AC1 battle lv 2 - epilogue 2": LocationData(5, RegionName.VILLAGE, 0x0a36f9, 0x80, "AC1 epilogue 2"),
    "AC1 battle lv2 - miracle 2": LocationData(6, RegionName.VILLAGE, 0x0a36f9, 0x80, "AC1 miracle 2"),
    "AC1 damageless": LocationData(7, RegionName.LOWER_VOLCANO, 0x0a36f9, 0x08, "027 Adamantoise"),
    "AC1 under 30 seconds": LocationData(8, RegionName.LOWER_VOLCANO, 0x0a36f9, 0x20, "029 Adamantoise"),
    "AC1 under 25 seconds": LocationData(9, RegionName.LOWER_VOLCANO, 0x0a36f9, 0x10, "031 Cactuar"),
        #"AC1 battle lv 5 - epilogue 3": LocationData(10, RegionName.LOWER_VOLCANO, 0x0a36f9, 0x40, "AC1 epilogue 3"),
    "AC1 battle lv5 - miracle 3": LocationData(11, RegionName.LOWER_VOLCANO, 0x0a36f9, 0x40, "AC1 miracle 3"),
    "AC1 battle lv5 - reward": LocationData(12, RegionName.LOWER_VOLCANO, 0x0a36f9, 0x40, "034 Cactuar"),
    # lower and middle volcano
    "Magnifying glass": LocationData(13, RegionName.LOWER_VOLCANO, 0x0a3601, 0x02, "Magnifying glass"),
    "Bomberwall silver": LocationData(14, RegionName.LOWER_VOLCANO, 0x0a360e, 0x40, "009 Bomb"),
    "Bomberwall gold": LocationData(15, RegionName.LOWER_VOLCANO, 0x0a360e, 0x10, "010 Bomb"),
    "Volcano base ledge card": LocationData(16, RegionName.LOWER_VOLCANO, 0x0a360e, 0x04, "013 Lamia"),
    "Cliffhanger silver": LocationData(17, RegionName.MIDDLE_VOLCANO, 0x0a373f, 0x20, "025 Adamantoise"),
    "Cliffhanger gold": LocationData(18, RegionName.MIDDLE_VOLCANO, 0x0a373f, 0x10, "026 Adamantoise"),
    "Volcano lava island card": LocationData(72, RegionName.VOLCANO_LAVA_ISLAND, 0x0a3613, 0x80, "032 Cactuar"),
    # village outskirts
        #"Bluebay card": LocationData(19, RegionName.VILLAGE_OUTSKIRTS, 0x0a361e, 0x10, "Bluebay"),
    "Slide card": LocationData(20, RegionName.VILLAGE_OUTSKIRTS, 0x0a361a, 0x20, "108 Bahamut"),
    "Bubble bounce silver": LocationData(21, RegionName.VILLAGE_OUTSKIRTS, 0x0a3617, 0x04, "70 Bismarck"),
    "Bubble bounce gold": LocationData(22, RegionName.VILLAGE_OUTSKIRTS, 0x0a3617, 0x01, "71 Bismarck"),
    "Beach card": LocationData(23, RegionName.VILLAGE_OUTSKIRTS, 0x0a360e, 0x02, "14 Lamia"),
    # LL1
    "LL1 battle lv1 - unlock lv2": LocationData(24, RegionName.LOWER_VOLCANO, 0x0a370b, 0x08, "LL1 battle lv2 access"),
    "LL1 battle lv1 - miracle 1": LocationData(25, RegionName.LOWER_VOLCANO, 0x0a370b, 0x08, "LL1 miracle 1"),
    "LL1 battle lv2 - unlock lv4": LocationData(26, RegionName.LL1_BATTLE_LV2, 0x0a370b, 0x04, "LL1 battle lv4 access"),
    "LL1 battle lv2 - unlock trial": LocationData(27, RegionName.LL1_BATTLE_LV2, 0x0a370b, 0x04, "LL1 trial access"),
    "LL1 battle lv2 - unlock miracle 2": LocationData(28, RegionName.LL1_BATTLE_LV2, 0x0a370b, 0x04, "LL1 miracle 2"),
    "LL1 battle lv4 - unlock lv5": LocationData(29, RegionName.LL1_BATTLE_LV4, 0x0a370b, 0x02, "LL1 battle lv5 access"),
    "LL1 battle lv4 - secret 3": LocationData(30, RegionName.LL1_BATTLE_LV4, 0x0a370b, 0x02, "Yelro"),
    "LL1 battle lv5 - secret 4": LocationData(31, RegionName.LL1_BATTLE_LV4, 0x0a370b, 0x01, "043 Titan"),
    "LL1 trial - secret 5": LocationData(72, RegionName.LL1_TRIAL, 0x0a370a, 0x80, "007 Bomb"),
    "LL1 trial - secret 6": LocationData(71, RegionName.LL1_TRIAL, 0x0a370a, 0x40, "LL1 miracle 3"),
    "LL1 trial - secret 7": LocationData(73, RegionName.LL1_TRIAL, 0x0a370a, 0x20, "008 Bomb"),
    # Dueler X, blazing blocks and Gelp house
    "Dueler X - beginner deck": LocationData(32, RegionName.VOLCANO_CAVE, 0x0a3678, 0x08), #this is the actual deck item address
    "Dueler X - card 1": LocationData(33, RegionName.VOLCANO_CAVE, 0x0a3619, 0x02, "114 Goblin"),
    "Dueler X - card 2": LocationData(34, RegionName.VOLCANO_CAVE, 0x0a3619, 0x02, "116 Goblin"),
    "Dueler X - card 3": LocationData(35, RegionName.VOLCANO_CAVE, 0x0a3619, 0x02, "117 Goblin"),
    "Behemoth - card reward": LocationData(36, RegionName.VOLCANO_LAVA_LAKE, 0xa03614, 0x10, "091 Iron Giant"),
    "Dueler X - trainer deck": LocationData(37, RegionName.VOLCANO_LAVA_LAKE, 0x0a3664, 0x01, "Trainer Deck"),
    "Blazing blocks silver": LocationData(38, RegionName.VOLCANO_LAVA_LAKE, 0x0a360F, 0x40, "001 Ifrit"),
    "Blazing blocks gold": LocationData(39, RegionName.VOLCANO_LAVA_LAKE, 0x0a360F, 0x2, "002 Ifrit"),
    "Blowgun blitz silver": LocationData(40, RegionName.GELP_HOUSE, 0x0a360e, 0x01, "015 Lamia"),
    "Blowgun blitz gold": LocationData(41, RegionName.GELP_HOUSE, 0x0a360d, 0x20, "016 Lamia"),
    "Job juggler silver": LocationData(42, RegionName.GELP_HOUSE, 0x0a360d, 0x80, "017 Lamia"),
    "Job juggler gold": LocationData(43, RegionName.GELP_HOUSE, 0x0a360d, 0x60, "018 Lamia"),
    # UC1
    "UC1 - lv3 access": LocationData(44, RegionName.VOLCANO_LAVA_LAKE, 0x0a3713, 0x08, "UC1 battle lv3 access"),
    "UC1 - secret 5": LocationData(45, RegionName.VOLCANO_LAVA_LAKE, 0x0a3712, 0x80, "019 Phoenix"),
    "UC1 - miracle 3": LocationData(46, RegionName.VOLCANO_LAVA_LAKE, 0x0a3712, 0x40, "UC1 miracle 3"),
    "UC1 - secret 7": LocationData(47, RegionName.VOLCANO_LAVA_LAKE, 0x03712, 0x20, "020 Phoenix"),
    "UC1 battle lv3 - secret 2": LocationData(48, RegionName.UC1_BATTLE_LV3, 0x0a3713, 0x04, "UC1 battle lv4 access"),
    "UC1 battle lv3 - miracle 1": LocationData(49, RegionName.UC1_BATTLE_LV3, 0x0a3713, 0x04, "UC1 miracle 1"),
    "UC1 battle lv4 - dolly": LocationData(50, RegionName.UC1_BATTLE_LV4, 0x0a3713, 0x02, "Dolly"),
    "UC1 battle lv4 - lv5 access": LocationData(51, RegionName.UC1_BATTLE_LV4, 0x0a3713, 0x02, "UC1 battle lv5 access"),
    "UC1 battle lv5 - miracle 2": LocationData(52, RegionName.UC1_BATTLE_LV5, 0x0a3713, 0x01, "UC1 miracle 2"),
    # UC2
    "UC2 - secret 1 (1)": LocationData(53, RegionName.VOLCANO_SUMMIT, 0x0a3717, 0x08, "UC2 battle lv2 access"),
    "UC2 - secret 6": LocationData(54, RegionName.VOLCANO_SUMMIT, 0x0a3716, 0x40, "021 Phoenix"),
    "UC2 - secret 7": LocationData(55, RegionName.VOLCANO_SUMMIT, 0x0a3716, 0x20, "023 Phoenix"),
    "UC2 - secret 1 (2)": LocationData(56, RegionName.VOLCANO_SUMMIT, 0x0a3717, 0x08, "UC2 battle lv3 access"),
    "UC2 battle lv2 - secret 2": LocationData(57, RegionName.UC2_BATTLE_LV2, 0x0a3717, 0x04, "Belle"),
    "UC2 battle lv3 - unlock lv4": LocationData(58, RegionName.UC1_BATTLE_LV3, 0x0a3717, 0x02, "UC2 battle lv4 access"),
    "UC2 battle lv3 - unlock lv5": LocationData(59, RegionName.UC1_BATTLE_LV3, 0x0a3717, 0x02, "UC2 battle lv5 access"),
    "UC2 battle lv3 - miracle 1": LocationData(60, RegionName.UC2_BATTLE_LV5, 0x0a3717, 0x02, "UC2 miracle 1"),
    "UC2 battle lv4 - secret 4": LocationData(61, RegionName.UC2_BATTLE_LV4, 0x0a3717, 0x01, "UC2 miracle 3"),
    "UC2 battle lv5 - secret 5": LocationData(62, RegionName.UC2_BATTLE_LV5, 0x0a3716, 0x80, "UC2 miracle 2"),
    # Volcano mix up
    "Mole hole card": LocationData(63, RegionName.MOLE_HOLE, 0x0a3610, 0x02, "062 Mist Dragon"),
    "Chubby cake card": LocationData(64, RegionName.CHUBBY_CAKE, 0x0a361b, 0x20, "099 Odin"),
    "Silly scribbles silver": LocationData(65, RegionName.SCRIBBLES, 0x0a3612, 0x04, "045 Titan"),
    "Silly scribbles gold": LocationData(66, RegionName.SCRIBBLES, 0x0a3611, 0x80, "046 Titan"),
    "Carbuncle - Volcano": LocationData(67, RegionName.VOLCANO_CARBUNCLE, 0x0a3616, 0x40, "073 Carbuncle"),
    "Cheese chase silver": LocationData(68, RegionName.CHEESE, 0x0a3613, 0x20, "035 Cactuar"),
    "Cheese chase gold": LocationData(69, RegionName.CHEESE, 0x0a3613, 0x08, "036 Cactuar"),
    "Bebuzzu volcano": LocationData(70, RegionName.VOLCANO_BOSS, 0x0a3600, 0x01, "Fire crystal"),
}