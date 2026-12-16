from typing import NamedTuple, NewType, List, Optional

Address = NewType("Address", int)
Mask = NewType("Mask", int)
CardCode = NewType("CardCode", int)

class CardData(NamedTuple):
    code : CardCode
    address: Address
    mask: Mask
    requirements: Optional[List[int]] = None

card_table:dict[str,CardData] = {
    "001 Ifrit": CardData(1, 0x0a367f, 0x40),
    "002 Ifrit": CardData(2, 0x0a367f, 0x20, [1]),




    "007 Bomb": CardData(7, 0x0a367f, 0x01),
    "008 Bomb": CardData(8, 0x0a367e, 0x80),
    "009 Bomb": CardData(9, 0x0A367E, 0x40),
    "010 Bomb": CardData(10, 0x0A367E, 0x20, [9]),


    "013 Lamia": CardData(13, 0x0A367E, 0x04),
    "014 Lamia": CardData(14, 0x0a367e, 0x02),
    "015 Lamia": CardData(15, 0x0A367E, 0x01),
    "016 Lamia": CardData(16, 0x0A367D, 0x80, [15]),
    "017 Lamia": CardData(17, 0x0A367D, 0x40),
    "018 Lamia": CardData(18, 0x0A367D, 0x20, [18]),
    "019 Phoenix": CardData(19, 0x0A367d, 0x10),
    "020 Phoenix": CardData(20, 0x0A367d, 0x08),
    "021 Phoenix": CardData(21, 0x0A367d, 0x04),

    "023 Phoenix": CardData(23, 0x0A367D, 0x01),

    "025 Adamantoise": CardData(25, 0x0A367C, 0x40),
    "026 Adamantoise": CardData(26, 0x0A367C, 0x20),
    "027 Adamantoise": CardData(27, 0x0A367C, 0x10),

    "029 Adamantoise": CardData(29, 0x0A367C, 0x04),

    "031 Cactuar": CardData(31, 0x0A367C, 0x01),
    "032 Cactuar": CardData(32, 0x0A3683, 0x80),
    "033 Cactuar": CardData(33, 0x0A3683, 0x40),
    "034 Cactuar": CardData(34, 0x0A3683, 0x20),
    "035 Cactuar": CardData(35, 0x0A3683, 0x10),
    "036 Cactuar": CardData(36, 0x0A3683, 0x08, [35]),






    "043 Titan": CardData(43, 0x0A3682, 0x10),

    "045 Titan": CardData(45, 0x0a3682, 0x04),
    "046 Titan": CardData(46, 0x0a3682, 0x02, [45]),


    "061 Mist Dragon": CardData(61, 0x0A3680, 0x04),
    "062 Mist Dragon": CardData(62, 0x0A3680, 0x02),








    "070 Bismarck": CardData(70, 0x0A3687, 0x02),
    "071 Bismarck": CardData(71, 0x0A3687, 0x01, [70]),

    "073 Carbuncle": CardData(73, 0x0a3686, 0x40),


    "091 Iron Giant": CardData(91, 0x0a3684, 0x10),








    "099 Odin": CardData(99, 0x0a368b, 0x10),



    "103 Bahamut": CardData(103, 0x0A368B, 0x01),




    "108 Bahamut": CardData(108, 0x0a368a, 0x08),





    "114 Goblin": CardData(114, 0x0a3689, 0x20),

    "116 Goblin": CardData(116, 0x0a3689, 0x08),
    "117 Goblin": CardData(117, 0x0a3689, 0x04),

}