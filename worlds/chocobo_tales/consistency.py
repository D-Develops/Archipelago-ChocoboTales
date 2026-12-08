from .item_table import item_table
from .location_table import location_table

def validate_tables() -> None:
    item_codes = {
        item.code for item in item_table.values() if item.code is not None
    }
    seen: dict[str, str] = {}

    for loc_name, loc in location_table.items():
        if loc.native_item is None:
            continue

        if loc.native_item not in item_table:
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