from dataclasses import dataclass, field
from enum import Enum, auto

from modules.game_modules.card import Card, Suit, FACE_RANKS

class CardInstanceModifiers(Enum):
    pass


class CardInstanceMemoryTag(Enum):
    KILLED_PLAYER = auto()

@dataclass
class CardInstance:
    card: Card
    
    is_revealed: bool = False

    corruption: float = 0.0
    """Corruption: 0 < ... < 1."""
    memory_tags: set[CardInstanceMemoryTag] = field(default_factory=set)

    modifiers: list[CardInstanceModifiers] = field(default_factory=list)


    def get_value(self) -> int:
        return (10 if self.card.rank in FACE_RANKS else self.card.rank.value)

    def reveal(self) -> None:
        self.is_revealed = True