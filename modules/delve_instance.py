from modules.library import Library
from random import Random


class DelveInstance:
    def __init__(self, seed: str) -> None:
        self.RNG = Random(seed)

        self.library = Library(self.RNG)
        self.discard_pile = "DiscardPile"
        self.encounter = "Encounter"
    