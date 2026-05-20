from dataclasses import dataclass, field
from card_instance import CardInstance

@dataclass
class Adversary:
    source: CardInstance
    health: int

    hand: list[CardInstance] = field(default_factory=list)
