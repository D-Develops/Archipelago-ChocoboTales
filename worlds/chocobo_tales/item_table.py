from typing import NamedTuple, NewType, Optional
from BaseClasses import ItemClassification

Address = NewType("Address", int)
Mask = NewType("Mask", int)

class ItemData(NamedTuple):
    code: int
    classification: ItemClassification
    address: Optional[Address] = None
    mask: Optional[Mask] = None

item_table:dict[str,ItemData] = {
    # cards 1-130 (122 + 5 promo cards rounded up)
    "Card Pack 1":ItemData(1, ItemClassification.progression),
    "Card Pack 2":ItemData(2, ItemClassification.progression),
    "Card Pack 3":ItemData(3, ItemClassification.progression),
    "Card Pack 4":ItemData(4, ItemClassification.progression),
    "Card Pack 5":ItemData(5, ItemClassification.progression),
    "Card Pack 6":ItemData(6, ItemClassification.progression),
    "Card Pack 7":ItemData(7, ItemClassification.progression),
    "Card Pack 8":ItemData(8, ItemClassification.progression),
    "Card Pack 9":ItemData(9, ItemClassification.progression),
    "Card Pack 10":ItemData(10, ItemClassification.progression),
    "Card Pack 11": ItemData(11, ItemClassification.progression),
    "Card Pack 12": ItemData(12, ItemClassification.progression),
    "Card Pack 13": ItemData(13, ItemClassification.progression),
    "Card Pack 14": ItemData(14, ItemClassification.progression),
    "Card Pack 15": ItemData(15, ItemClassification.progression),
    "Card Pack 16": ItemData(16, ItemClassification.progression),
    "Card Pack 17": ItemData(17, ItemClassification.progression),
    "Card Pack 18": ItemData(18, ItemClassification.progression),
    "Card Pack 19": ItemData(19, ItemClassification.progression),
    "Card Pack 20": ItemData(20, ItemClassification.progression),

    # chocobos 131-200 (there's only 20 of them, so more than enough)
        #"Chubby": ItemData(131, ItemClassification.progression),
        #"Gazzy": ItemData(132, ItemClassification.progression),

    # epilogues and miracles 200-300 (about 50 for epilogues and 50 for miracles)
        #"AC1 epilogue 1": ItemData(201, ItemClassification.filler, 0x0a36f4, 0x80),
        #"AC1 miracle 1": ItemData(202, ItemClassification.progression), # gazzy baloon pop
        #"AC1 epilogue 2": ItemData(203, ItemClassification.filler, 0x0a36f4, 0x40),
    "AC1 miracle 2": ItemData(204, ItemClassification.progression, 0x0a35ff, 0x40), # gives chubby his meat to open lower volcano
        #"AC1 epilogue 3": ItemData(205, ItemClassification.filler, 0x0a36f4, 0x20),
    "AC1 miracle 3": ItemData(206, ItemClassification.progression, 0x0a35ff, 0x20), # moves rock hiding 033 Cactuar
    "LL1 miracle 1": ItemData(208, ItemClassification.progression, 0x0a35fe, 0x08), # makes the bean grow

    # unlocks 300-400
    "LL1 battle lv2 access": ItemData(207, ItemClassification.progression, 0x0a3704, 0x02),

    # events and items 400-500
        #"Tutorial End": ItemData(401, ItemClassification.progression), # after winning AC1_battle_1
    "Magnifying glass": ItemData(402, ItemClassification.useful, 0x0a367b, 0x02),
}