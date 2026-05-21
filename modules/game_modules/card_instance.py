from dataclasses import dataclass, field
from enum import Enum, auto

from modules.game_modules.card import Card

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