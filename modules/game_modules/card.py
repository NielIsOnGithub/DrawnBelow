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

FACE_RANKS = [Rank.JACK, Rank.QUEEN, Rank.KING]

@dataclass
class Card:
    suit: Suit
    rank: Rank

