from dataclasses import dataclass
from enum import Enum, auto

class Suit(Enum):
    HEART = auto()
    DIAMOND = auto()
    SPADE = auto()
    CLUB = auto()

class Rank(Enum):
    ACE = auto()
    TWO = auto()
    THREE = auto()
    FOUR = auto()
    FIVE = auto()
    SIX = auto()
    SEVEN = auto()
    EIGHT = auto()
    NINE = auto()
    TEN = auto()
    JACK = auto()
    QUEEN = auto()
    KING = auto()

@dataclass
class CardBase:
    suit: Suit
    rank: Rank