from dataclasses import dataclass, field

from modules.game_modules.card_instance import CardInstance

@dataclass
class Hand:
    cards: list[CardInstance] = field(default_factory=list)
    is_doubled: bool = False

    def add(self, card_inst: CardInstance) -> None:
        self.cards.append(card_inst)

    def pop(self, index: int = -1):
        return self.cards.pop(index)

    def doubled(self) -> None:
        self.is_doubled = True


    def __getitem__(self, index: int):
        return self.cards[index]

    def __iter__(self):
        return iter(self.cards)
    
    def __len__(self):
        return len(self.cards)