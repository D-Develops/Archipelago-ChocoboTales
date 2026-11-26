
from worlds.AutoWorld import World
from . import items, locations, rules

class ChocoboTalesWorld(World):
    game = "Final Fantasy Fables: Chocobo Tales"
    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID