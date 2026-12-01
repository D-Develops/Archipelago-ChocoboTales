from worlds._bizhawk.client import BizHawkClient
from worlds._bizhawk.context import BizHawkContext
from CommonClient import logger

class ChocoboTalesClient(BizHawkClient):
    game = "Chocobo Tales"
    system = "NDS"

    async def validate_rom(self, ctx: "BizHawkClientContext") -> bool:
        return True

    async def game_watcher(self, ctx: "BizHawkClientContext") -> None:
        logger.info("Game watcher is watching")

if __name__ == "__main__":
    from worlds._bizhawk.context import launch
    launch()