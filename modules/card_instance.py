from dataclasses import dataclass, field
from enum import Enum, auto
from modules.card import Card

class CardInstanceModifiers(Enum):
    pass


class CardInstanceMemoryTag(Enum):
    KILLED_PLAYER = auto()

@dataclass
class CardInstance:
    card: Card

    corruption: int = 0
    memory_tags: set[str] = field(default_factory=set)

    modifiers: list[CardInstanceModifiers] = field(default_factory=list)