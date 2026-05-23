from random import Random

from modules.game_modules.library import Library
from modules.game_modules.encounter import Encounter

class Delve:
    def __init__(self, seed: str) -> None:
        self.RNG = Random(seed)

        self.chapter: int = 1

        self.library = Library(self.RNG)

        self.encounter: Encounter
        self.encounter_count: int = 0

        self.player_health: int = 40

    def begin_encounter(self):
        self.encounter_count += 1
        
        self.encounter = Encounter(
            library=self.library,
            player_health=self.player_health
        )

    