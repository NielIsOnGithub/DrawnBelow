from random import Random
from collections import deque

from modules.game_modules.card_instance import CardInstance
from modules.game_modules.card import Card, Suit, Rank, ENUM_TO_STR_DICT

class Library:
    """Contains the deck and functions the dungeon uses."""

    def __init__(self, random: Random) -> None:
        self.RNG = random

        self.discard_pile: list[CardInstance] = []
        self.card_pile: deque[CardInstance] = deque([
            CardInstance(Card(suit, rank))
            for rank in Rank
            for suit in Suit
        ])
        self.shuffle()

    def shuffle(self, *, shuffle_back_graveyard: bool = False):
        if shuffle_back_graveyard:
            self.card_pile += self.discard_pile
            self.discard_pile.clear()

        self.RNG.shuffle(self.card_pile)

    def to_bottom(self, card_instance: CardInstance):
        self.card_pile.appendleft(card_instance)

    def draw(self) -> CardInstance:
        return self.card_pile.pop()

    def __repr__(self) -> str:
        return "\n".join([
            f"\t{ENUM_TO_STR_DICT[card_instance.card.rank]} {ENUM_TO_STR_DICT[card_instance.card.suit]}"
            for card_instance in self.card_pile
        ])