from dataclasses import dataclass
from enum import Enum, auto
from typing import Literal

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

type FaceRank = Literal[Rank.JACK, Rank.QUEEN, Rank.KING]

ENUM_TO_STR_DICT: dict[Enum, str] = {
    Suit.HEART: "♥",
    Suit.DIAMOND: "♦",
    Suit.SPADE: "♠",
    Suit.CLUB: "♣",

    Rank.ACE: "A",
    Rank.TWO: "2",
    Rank.THREE: "3",
    Rank.FOUR: "4",
    Rank.FIVE: "5",
    Rank.SIX: "6",
    Rank.SEVEN: "7",
    Rank.EIGHT: "8",
    Rank.NINE: "9",
    Rank.TEN: "10",
    Rank.JACK: "J",
    Rank.QUEEN: "Q",
    Rank.KING: "K",
}

@dataclass
class Card:
    suit: Suit
    rank: Rank

