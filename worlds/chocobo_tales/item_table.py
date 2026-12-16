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
    "Card Pack 21": ItemData(21, ItemClassification.useful),
    "Card Pack 22": ItemData(22, ItemClassification.useful),
    "Card Pack 23": ItemData(23, ItemClassification.useful),
    "Card Pack 24": ItemData(24, ItemClassification.useful),
    "Card Pack 25": ItemData(25, ItemClassification.useful),
    "Card Pack 26": ItemData(26, ItemClassification.useful),
    "Card Pack 27": ItemData(27, ItemClassification.useful),
    "Card Pack 28": ItemData(28, ItemClassification.useful),
    "Card Pack 29": ItemData(29, ItemClassification.useful),
    "Card Pack 30": ItemData(30, ItemClassification.useful),
    "Card Pack 31": ItemData(31, ItemClassification.useful),
    "Card Pack 32": ItemData(32, ItemClassification.useful),
    "Card Pack 33": ItemData(33, ItemClassification.useful),
    "Card Pack 34": ItemData(34, ItemClassification.useful),
    "Card Pack 35": ItemData(35, ItemClassification.useful),
    "Card Pack 36": ItemData(36, ItemClassification.useful),
    "Card Pack 37": ItemData(37, ItemClassification.filler),
    "Card Pack 38": ItemData(38, ItemClassification.filler),
    "Card Pack 39": ItemData(39, ItemClassification.filler),
    "Card Pack 40": ItemData(40, ItemClassification.filler),
    "Card Pack 41": ItemData(41, ItemClassification.filler),

    # chocobo 131-200 (there's only 20 of them, so more than enough, even if we successfully added the overworlds)
        #"Chubby": ItemData(131, ItemClassification.progression),
        #"Gazzy": ItemData(132, ItemClassification.progression),
        #"Bluebay": ItemData(133, ItemClassification.filler, 0x0a367a, 0x20),
    "Yelro": ItemData(134, ItemClassification.filler, 0x0a361e, 0x04),
    "Dolly": ItemData(135, ItemClassification.progression, 0x0a361e, 0x08),
    "Belle": ItemData(136, ItemClassification.progression, 0x0a361e, 0x01),

    # epilogues and miracles 200-300 (about 50 for epilogues and 50 for miracles)
        #"AC1 epilogue 1": ItemData(201, ItemClassification.filler, 0x0a36f4, 0x80),
        #"AC1 miracle 1": ItemData(202, ItemClassification.progression), # gazzy baloon pop
        #"AC1 epilogue 2": ItemData(203, ItemClassification.filler, 0x0a36f4, 0x40),
    #"AC1 miracle 2": ItemData(204, ItemClassification.progression, 0x0a35ff, 0x40), # gives chubby his meat to open lower volcano
        #"AC1 epilogue 3": ItemData(205, ItemClassification.filler, 0x0a36f4, 0x20),
    #"AC1 miracle 3": ItemData(206, ItemClassification.progression, 0x0a35ff, 0x20), # moves rock hiding 033 Cactuar
    #"LL1 miracle 1": ItemData(208, ItemClassification.progression, 0x0a35fe, 0x08), # makes the bean grow
    #"LL1 miracle 2": ItemData(210, ItemClassification.progression, 0x0a35fe, 0x04), # makes the rock wall explode
    #"LL1 miracle 3": ItemData(212, ItemClassification.progression, 0x0a35fe, 0x02), # makes vines grow towards lava island
    #"UC1 miracle 1": ItemData(214, ItemClassification.progression, 0x0a35fd, 0x20), # makes it rain
    #"UC1 miracle 2": ItemData(216, ItemClassification.progression, 0x0a35fd, 0x10),
    #"UC1 miracle 3": ItemData(218, ItemClassification.progression, 0x0a35fd, 0x08),
    #"UC2 miracle 1": ItemData(220, ItemClassification.progression, 0x0a3600, 0x02), # activate fire crystal
    #"UC2 miracle 2": ItemData(222, ItemClassification.filler, 0x0a35fd, 0x01), # cut carbuncle rope
    #"UC2 miracle 3": ItemData(224, ItemClassification.progression, 0x0a35fd, 0x02), # open volcano shortcut

    # unlocks 300-400
    "LL1 battle lv2 access": ItemData(307, ItemClassification.progression, 0x0a3704, 0x02),
    "LL1 battle lv4 access": ItemData(308, ItemClassification.progression, 0x0a370b, 0x80),
    "LL1 battle lv5 access": ItemData(309, ItemClassification.progression, 0x0a370b, 0x40),
    "LL1 trial access": ItemData(310, ItemClassification.progression, 0x0a370b, 0x20),
    "UC1 battle lv3 access": ItemData(311, ItemClassification.progression, 0x0a370c, 0x07),
    "UC1 battle lv4 access": ItemData(312, ItemClassification.progression, 0x0a3713, 0x80),
    "UC1 battle lv5 access": ItemData(313, ItemClassification.progression, 0x0a3713, 0x40),
    "UC2 battle lv2 access": ItemData(314, ItemClassification.progression, 0x0a3710, 0x02),
    "UC2 battle lv3 access": ItemData(315, ItemClassification.progression, 0x0a3710, 0x01),
    "UC2 battle lv4 access": ItemData(316, ItemClassification.progression, 0x0a3717, 0x80),
    "UC2 battle lv5 access": ItemData(317, ItemClassification.progression, 0x0a3717, 0x40),

    # events and items 400-500
        #"Tutorial End": ItemData(401, ItemClassification.progression), # after winning AC1_battle_1
    "Magnifying glass": ItemData(402, ItemClassification.useful, 0x0a367b, 0x02),
        #"Beginner deck": ItemData(403, ItemClassification.progression, 0x0a3678, 0x08),
    "Trainer Deck": ItemData(404, ItemClassification.progression, 0x0a3678, 0x10),
    "Fire crystal": ItemData(405, ItemClassification.progression, 0x0a3601, 0x08),
    "Nothing": ItemData(406, ItemClassification.filler),
}

CARD_PACK_NAMES: list[str] = [
    name
    for name, data in item_table.items()
    if data.code <= 122
]