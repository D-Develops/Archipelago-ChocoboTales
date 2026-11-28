from typing import NamedTuple
from BaseClasses import ItemClassification

class ItemData(NamedTuple):
    code: int
    classification: ItemClassification

item_table:dict[str,ItemData] = {
    # chocobos 131-150
    "Chubby": ItemData(131, ItemClassification.progression),
    "Gazzy": ItemData(132, ItemClassification.progression),
    # epilogues 151-200 (rounded up from 198)
    "Gazzy baloon pop": ItemData(151, ItemClassification.progression), # AC1 epilogue 1
    "Chubby meat": ItemData(152, ItemClassification.progression), # AC1 epilogue 2
    "Farm rock move": ItemData(153, ItemClassification.useful), # AC1 epilogue 3
    # events and items 201 onward
    "Tutorial End": ItemData(201, ItemClassification.progression), # after winning AC1_battle_1
    "Magnifying Glass": ItemData(202, ItemClassification.useful),
    # cards 1-130 (122 + 5 promo cards rounded up)
    "009 Bomb": ItemData(9, ItemClassification.filler),
    "010 Bomb": ItemData(10, ItemClassification.filler),
    "013 Lamia": ItemData(13, ItemClassification.filler),
    "027 Adamantoise": ItemData(27, ItemClassification.filler),
    "029 Adamantoise": ItemData(29, ItemClassification.useful),
    "031 Cactuar": ItemData(31, ItemClassification.filler),
    "033 Cactuar": ItemData(33, ItemClassification.useful),
    "034 Cactuar": ItemData(34, ItemClassification.filler),
    "061 Mist Dragon": ItemData(61, ItemClassification.filler),
    "103 Bahamut": ItemData(103, ItemClassification.useful),
}


def items():
    return item_table