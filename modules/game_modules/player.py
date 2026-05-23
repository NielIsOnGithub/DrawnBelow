from dataclasses import dataclass, field

from modules.game_modules.hand import Hand

@dataclass
class Player:
    health: int

    hands: list[Hand] = field(default_factory=list)
