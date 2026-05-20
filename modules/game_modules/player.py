from dataclasses import dataclass, field

from modules.game_modules.card_instance import CardInstance

@dataclass
class Player:
    health: int

    hand: list[CardInstance] = field(default_factory=list)
