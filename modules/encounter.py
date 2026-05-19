from enum import Enum, auto
from modules.card_instance import CardInstance
from modules.card import Rank, Suit, FaceRank
from modules.library import Library

class Mood(Enum):
    pass

class Hand:
    owner: CardInstance

    cards: list[CardInstance]

class Encounter:
    def __init__(self, library: Library, min_face_count: int = 2) -> None:
        revealed_cards: list[CardInstance] = self.__get_revealed_cards(library, min_face_count)
        self.__get_moods(revealed_cards)
        [library.to_bottom(card_inst) for card_inst in revealed_cards if card_inst.card.rank != FaceRank]

        self.adversaries: list[Hand]

    def __get_moods(self, revealed_cards: list[CardInstance]):
        suit_counts: dict[Suit, int] = {
            Suit.HEART: 0,
            Suit.DIAMOND: 0,
            Suit.SPADE: 0,
            Suit.CLUB: 0,
        }
        for card_inst in revealed_cards:
            suit_counts[card_inst.card.suit] += 1

        primary_suit, secondary_suit = sorted(
            suit_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )[1]



    def __get_revealed_cards(self, library: Library, face_count: int = 2) -> list[CardInstance]:
        revealed_cards: list[CardInstance] = []

        while face_count > 0:
            card_inst = library.draw()

            revealed_cards.append(card_inst)
            if card_inst.card.rank in [Rank.JACK, Rank.QUEEN, Rank.KING]:
                face_count += 1
        
        return revealed_cards