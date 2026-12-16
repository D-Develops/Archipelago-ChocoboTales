from enum import Enum, StrEnum
from typing import NamedTuple, Optional
from rule_builder.rules import Rule, Has, HasAll, HasFromList
from .item_table import CARD_PACK_NAMES

class RegionName(StrEnum):
    EARLY_FARM = "Early Farm"
    VILLAGE = "Village"
    LOWER_VOLCANO = "Lower Volcano"
    FARM_ROCK = "Farm Rock"
    VILLAGE_OUTSKIRTS = "Village Outskirts"
    LL1_BATTLE_LV2 = "LL1 Battle lv2"
    MIDDLE_VOLCANO = "Middle Volcano"
    LL1_BATTLE_LV4 = "LL1 Battle lv4"
    LL1_BATTLE_LV5 = "LL1 Battle lv5"
    LL1_TRIAL = "LL1 Trial"
    VOLCANO_LAVA_ISLAND = "Volcano Lava Island"
    VOLCANO_CAVE = "Volcano Cave"
    VOLCANO_LAVA_LAKE = "Volcano Lava Lake"
    GELP_HOUSE = "Gelp House"
    UC1_BATTLE_LV3 = "UC1 Battle lv3"
    UC1_BATTLE_LV4 = "UC1 Battle lv4"
    UC1_BATTLE_LV5 = "UC1 Battle lv5"
    MOLE_HOLE = "Mole Hole"
    CHUBBY_CAKE = "Chubby Cake"
    SCRIBBLES = "Scribbles"
    VOLCANO_SUMMIT = "Volcano Summit"
    UC2_BATTLE_LV2 = "UC2 Battle lv2"
    UC2_BATTLE_LV3 = "UC2 Battle lv3"
    UC2_BATTLE_LV4 = "UC2 Battle lv4"
    UC2_BATTLE_LV5 = "UC2 Battle lv5"
    VOLCANO_CARBUNCLE = "Volcano Carbuncle"
    CHEESE = "Cheese"
    VOLCANO_BOSS = "Volcano Boss"

class Exit(NamedTuple):
    destination: RegionName
    rule: Optional[Rule] = None # None means always accessible

region_exits_table: dict[RegionName, list[Exit]] = {
    RegionName.EARLY_FARM: [
        Exit(RegionName.VILLAGE),
    ],
    RegionName.VILLAGE: [
        #Exit(RegionName.FARM_ROCK, Has("AC1 miracle 3")),
        Exit(RegionName.FARM_ROCK),
        #Exit(RegionName.LOWER_VOLCANO, Has("AC1 miracle 2")),
        Exit(RegionName.LOWER_VOLCANO),
        #Exit(RegionName.VILLAGE_OUTSKIRTS, Has("AC1 miracle 2")),
        Exit(RegionName.VILLAGE_OUTSKIRTS),
        Exit(RegionName.GELP_HOUSE, Has("Trainer Deck") & HasFromList(*CARD_PACK_NAMES, count=8)),
        #Exit(RegionName.CHUBBY_CAKE, Has("UC1 miracle 2")),
        Exit(RegionName.CHUBBY_CAKE, HasAll("UC1 battle lv5 access", "Trainer Deck") & HasFromList(*CARD_PACK_NAMES, count=8)),
        Exit(RegionName.SCRIBBLES, Has("Dolly")),
        Exit(RegionName.CHEESE, Has("Belle")),
    ],
    RegionName.LOWER_VOLCANO: [
        #Exit(RegionName.MIDDLE_VOLCANO, Has("LL1 miracle 1")),
        Exit(RegionName.MIDDLE_VOLCANO),
        Exit(RegionName.LL1_BATTLE_LV2, Has("LL1 battle lv2 access")),
        Exit(RegionName.LL1_BATTLE_LV4, Has("LL1 battle lv4 access")),
        Exit(RegionName.LL1_BATTLE_LV5, Has("LL1 battle lv5 access")),
        Exit(RegionName.LL1_TRIAL, Has("LL1 trial access")),
        #Exit(RegionName.MOLE_HOLE, Has("UC1 miracle 3")),
        Exit(RegionName.MOLE_HOLE, Has("Trainer Deck") & HasFromList(*CARD_PACK_NAMES, count=8)),
    ],
    RegionName.MIDDLE_VOLCANO: [
        #Exit(RegionName.VOLCANO_LAVA_ISLAND, Has("LL1 miracle 3")),
        Exit(RegionName.VOLCANO_LAVA_ISLAND, Has("LL1 trial access")),
        #Exit(RegionName.VOLCANO_CAVE, Has("LL1 miracle 2")),
        Exit(RegionName.VOLCANO_CAVE, Has("LL1 battle lv2 access")),
        #Exit(RegionName.VOLCANO_CARBUNCLE, Has("UC2 miracle 3"))
        Exit(RegionName.VOLCANO_CARBUNCLE, HasAll("UC2 battle lv4 access", "UC1 battle lv3 access", "Trainer Deck") & HasFromList(*CARD_PACK_NAMES, count=8))
    ],
    RegionName.VOLCANO_CAVE: [
        Exit(RegionName.VOLCANO_LAVA_LAKE, Has("Trainer Deck")),
    ],
    RegionName.VOLCANO_LAVA_LAKE: [
        Exit(RegionName.UC1_BATTLE_LV3, Has("UC1 battle lv3 access")),
        Exit(RegionName.UC1_BATTLE_LV4, Has("UC1 battle lv4 access")),
        Exit(RegionName.UC1_BATTLE_LV5, Has("UC1 battle lv5 access")),
        #Exit(RegionName.VOLCANO_SUMMIT, Has("UC1 miracle 1")),
        Exit(RegionName.VOLCANO_SUMMIT, Has("UC1 battle lv3 access")),
    ],
    RegionName.VOLCANO_SUMMIT: [
        Exit(RegionName.UC2_BATTLE_LV2, Has("UC2 battle lv2 access")),
        Exit(RegionName.UC2_BATTLE_LV3, Has("UC2 battle lv3 access")),
        Exit(RegionName.UC2_BATTLE_LV4, Has("UC2 battle lv4 access")),
        Exit(RegionName.UC2_BATTLE_LV5, Has("UC2 battle lv5 access")),
        #Exit(RegionName.VOLCANO_BOSS, HasAll("UC2 miracle 1","Trainer Deck") & HasFromList(*CARD_PACK_NAMES, count=10)),
        Exit(RegionName.VOLCANO_BOSS,
             HasAll("UC2 battle lv3 access", "Trainer Deck") & HasFromList(*CARD_PACK_NAMES, count=8)),
    ],
}

def entrance_name(origin : RegionName, destination: RegionName) -> str:
    return f"{origin.value} -> {destination.value}"