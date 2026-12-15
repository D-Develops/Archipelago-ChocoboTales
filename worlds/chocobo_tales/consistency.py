from .item_table import item_table
from .location_table import location_table
from .card_table import card_table

SAVE_DATA_START = 0x0a35fa
SAVE_DATA_END = 0x0a377c

def validate_tables() -> None:
    seen: dict[str, str] = {}
    valid_names = set(item_table) | set(card_table)

    for loc_name, loc in location_table.items():
        #check addresses
        if loc.address < SAVE_DATA_START or loc.address > SAVE_DATA_END:
            raise ValueError(
                f"Location {loc_name!r} references address={loc.address}, which is outside of save data range."
            )
        #check names
        if loc.native_item is None:
            continue

        if loc.native_item not in valid_names:
            raise ValueError(
                f"Location {loc_name!r} references native_item={loc.native_item}, "
                f"but no item with that name exists in item_table."
            )

        if loc.native_item in seen:
            raise ValueError(
                f"Locations {seen[loc.native_item]!r} and {loc_name!r} both claim "
                f"to natively grant item {loc.native_item}."
            )
        seen[loc.native_item] = loc_name