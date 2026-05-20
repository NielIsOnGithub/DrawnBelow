from dataclasses import dataclass, field
from enum import Enum, auto

from modules.game_modules.card import Card, ENUM_TO_STR_DICT as TO_STR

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

    def to_discord_str(self) -> str:
        if self.is_revealed:
            suit, rank = self.card.suit, self.card.rank

            return f"[{TO_STR[rank]} {TO_STR[suit]}]"
        
        return "[? ?]"