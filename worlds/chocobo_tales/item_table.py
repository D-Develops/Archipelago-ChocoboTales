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
    "009 Bomb": ItemData(9, ItemClassification.filler, 0x0A367E, 0x40),
    "010 Bomb": ItemData(10, ItemClassification.filler, 0x0A367E, 0x20),
    "013 Lamia": ItemData(13, ItemClassification.filler, 0x0A367E, 0x04),
    "027 Adamantoise": ItemData(27, ItemClassification.filler, 0x0A367C, 0x10),
    "029 Adamantoise": ItemData(29, ItemClassification.useful, 0x0A367C, 0x04),
    "031 Cactuar": ItemData(31, ItemClassification.filler, 0x0A367C, 0x01),
    "033 Cactuar": ItemData(33, ItemClassification.useful, 0x0A3683, 0x40),
    "034 Cactuar": ItemData(34, ItemClassification.filler, 0x0A3683, 0x20),
    "061 Mist Dragon": ItemData(61, ItemClassification.filler, 0x0A3680, 0x04),
    "103 Bahamut": ItemData(103, ItemClassification.useful, 0x0A368B, 0x01),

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