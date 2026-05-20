from modules.game_modules.mood_effects.mood_effect_dict import MOOD_EFFECTS, MoodEffect
from modules.game_modules.card_instance import CardInstance, CardInstanceMemoryTag as MemoryTag
from modules.game_modules.adversary import Adversary
from modules.game_modules.player import Player
from modules.game_modules.card import Rank, Suit, ENUM_TO_STR_DICT as TO_STR
from modules.game_modules.library import Library

class Encounter:
    def __init__(self, library: Library, min_face_count: int = 2) -> None:
        revealed_cards: list[CardInstance] = self.__get_revealed_cards(library, min_face_count)
        self.mood, self.mood_effect = self.__get_mood_effect(revealed_cards)

        self.adversary_count = self.mood_effect.get_adversary_count(min_face_count)
        self.adversary_hit_threshold = self.mood_effect.get_adversary_hit_threshold()

        self.adversaries: list[Adversary] = self.__get_adversaries(
            revealed_cards,
            self.adversary_count
        )

        self.player = Player(
            self.mood_effect.get_player_health(35)
        )
        
        [library.to_bottom(card_inst) for card_inst in revealed_cards]
        library.shuffle()

        for x in [self.player] + self.adversaries + [self.player] + self.adversaries:
            card_inst = library.draw()
            card_inst.is_revealed = isinstance(x, Player) or len(x.hand) == 0

            x.hand.append(card_inst)

    def mood_to_discord_str(self) -> str:
        a, b = self.mood[0], self.mood[1]

        return f"({TO_STR[a]}/{TO_STR[b]}) {self.mood_effect.name}"

    def adversaries_to_discord_str(self) -> str:
        return "\n".join(
            f"{adv.source.card.rank.name} of {adv.source.card.suit.name}S\n> " + " ".join(
                card_inst.to_discord_str()
                for card_inst in adv.hand
            )
            for adv in self.adversaries
        )
    
    def player_to_discord_str(self) -> str:
        return "> " + " ".join(
            card_inst.to_discord_str()
            for card_inst in self.player.hand
        )

    def __get_mood_effect(self, revealed_cards: list[CardInstance]) -> tuple[tuple[Suit, Suit], MoodEffect]:
        suit_counts: dict[Suit, int] = {
            Suit.HEART: 0,
            Suit.DIAMOND: 0,
            Suit.SPADE: 0,
            Suit.CLUB: 0,
        }
        for card_inst in revealed_cards:
            suit_counts[card_inst.card.suit] += 1

        sorted_suit_counts = sorted(
            suit_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        primary_suit = sorted_suit_counts[0][0]
        secondary_suit: Suit
        if len(set(count for _, count in sorted_suit_counts)) == 1:
            secondary_suit = primary_suit
        else:
            secondary_suit = sorted_suit_counts[1][0]

        mood = (primary_suit, secondary_suit)
        return mood, MOOD_EFFECTS[mood]

    def __get_revealed_cards(self, library: Library, face_count: int = 2) -> list[CardInstance]:
        revealed_cards: list[CardInstance] = []

        while face_count > 0:
            card_inst = library.draw()

            revealed_cards.append(card_inst)
            if card_inst.card.rank in [Rank.JACK, Rank.QUEEN, Rank.KING]:
                face_count -= 1
        
        return revealed_cards

    def __get_adversaries(self, revealed_cards: list[CardInstance], adversary_count: int) -> list[Adversary]:
        adversaries: list[Adversary] = []
        FACE_CARDS = [Rank.JACK, Rank.QUEEN, Rank.KING]

        attempts, max_attempts = 0, 3 * len(revealed_cards)
        while adversary_count > 0 and attempts <= max_attempts:
            card_inst = revealed_cards.pop(0)
            attempts += 1

            if (
                card_inst.card.rank in FACE_CARDS or
                MemoryTag.KILLED_PLAYER in card_inst.memory_tags and card_inst.corruption >= 0.75
            ):
                adversary = self.__make_adversary(card_inst)

                adversaries.append(adversary)
                adversary_count -= 1

                continue
                
            revealed_cards.append(card_inst)
                
        return adversaries
    
    def __make_adversary(self, card_instance: CardInstance) -> Adversary:
        adversary_base_health: int
        if card_instance.card.rank in [Rank.KING, Rank.QUEEN, Rank.JACK]:
            adversary_base_health = Rank.JACK.value + round(card_instance.corruption + (
                card_instance.card.rank.value - 
                Rank.JACK.value + 
                (card_instance.card.rank == Rank.KING)
            ))
        else:
            adversary_base_health = 10 + int(2 * card_instance.corruption)

        adversary_health = self.mood_effect.get_adversary_health(
            adversary_base_health
        )

        return Adversary(
            card_instance, 
            adversary_health
        )

    