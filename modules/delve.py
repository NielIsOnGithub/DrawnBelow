from random import Random
from modules.card_instance import CardInstance
from modules.library import Library
from modules.encounter import Encounter

class Delve:
    def __init__(self, seed: str) -> None:
        self.RNG = Random(seed)

        self.chapter: int = 1
        
        self.library = Library(self.RNG)
        self.encounter = Encounter(self.library)

    