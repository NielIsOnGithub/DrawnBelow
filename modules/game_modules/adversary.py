from dataclasses import dataclass, field

from modules.game_modules.card_instance import CardInstance
from modules.game_modules.hand import Hand

@dataclass
class Adversary:
    source: CardInstance
    health: int
    hand_threshold: int

    hands: list[Hand] = field(default_factory=list)
