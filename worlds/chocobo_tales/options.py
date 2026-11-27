from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle

class HardMode(Toggle):
    """
    In hard mode all minigames and microgames are included in the itempool.
    """
    display_name = "Hard Mode"

@dataclass
class ChocoboTalesOptions(PerGameCommonOptions):
    hard_mode: HardMode