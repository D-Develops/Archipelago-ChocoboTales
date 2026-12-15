from typing import NamedTuple, NewType, List, Optional

Address = NewType("Address", int)
Mask = NewType("Mask", int)

class CardData(NamedTuple):
    code : int
    address: Address
    mask: Mask
    requirements: Optional[List[int]] = None

card_table:dict[int,CardData] = {
    "009 Bomb": CardData(9, 0x0A367E, 0x40),
    "010 Bomb": CardData(10, 0x0A367E, 0x20, [9]),
    "013 Lamia": CardData(13, 0x0A367E, 0x04),
    "027 Adamantoise": CardData(27, 0x0A367C, 0x10),
    "029 Adamantoise": CardData(29, 0x0A367C, 0x04),
    "031 Cactuar": CardData(31, 0x0A367C, 0x01),
    "033 Cactuar": CardData(33, 0x0A3683, 0x40),
    "034 Cactuar": CardData(34, 0x0A3683, 0x20),
    "061 Mist Dragon": CardData(61, 0x0A3680, 0x04),
    "103 Bahamut": CardData(103, 0x0A368B, 0x01),
}