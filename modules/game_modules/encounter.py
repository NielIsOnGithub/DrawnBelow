from modules.game_modules.mood_effects.mood_effect_dict import MOOD_EFFECTS, MoodEffect
from modules.game_modules.card_instance import CardInstance, CardInstanceMemoryTag as MemoryTag
from modules.game_modules.adversary import Adversary
from modules.game_modules.player import Player
from modules.game_modules.card import Rank, Suit
from modules.game_modules.library import Library
from modules.game_modules.hand import Hand

class Encounter:
    def __init__(self, *, library: Library, player_health: int, min_face_count: int = 2) -> None:
        revealed_cards: list[CardInstance] = self.__get_revealed_cards(library, min_face_count)
        self.mood, self.mood_effect = self.__get_mood_effect(revealed_cards)

        self.adversaries: list[Adversary] = self.__get_adversaries(
            revealed_cards,
            self.mood_effect.get_adversary_count(min_face_count)
        )

        self.player = Player(player_health)
        
        [library.to_bottom(card_inst) for card_inst in revealed_cards]
        library.shuffle()

        self.hand_index = 0
        for owner in [self.player] + self.adversaries + [self.player] + self.adversaries:
            card_inst = library.draw()
            card_inst.is_revealed = isinstance(owner, Player)

            if len(owner.hands) == 0:
                owner.hands.append(Hand())

            owner.hands[self.hand_index].add(card_inst)

        self.__library = library

    #region action_*
    def action_hit(self, owner: Adversary | Player):
        card_inst = self.__library.draw()
        card_inst.reveal()

        owner.hands[self.hand_index].add(card_inst)
    
    def action_split(self, owner: Adversary | Player):
        card_inst = owner.hands[self.hand_index].pop()

        owner.hands.append(Hand([card_inst]))
    
    def action_double(self, owner: Adversary | Player):
        card_inst = self.__library.draw()

        hand = owner.hands[self.hand_index]
        hand.add(card_inst)
        hand.doubled()

        self.action_stand(owner)

    def action_stand(self, owner: Adversary | Player):
        if self.hand_index < len(owner.hands) - 1:
            self.hand_index += 1

            return
        
        [card_inst.reveal() for hand in owner.hands for card_inst in hand]

        if isinstance(owner, Adversary):
            return

        for adversary in self.adversaries:
            self.action_adversary(adversary)
    
    def action_adversary(self, owner: Adversary):
        if self.can_split(owner):
            self.action_split(owner)

        while self.can_hit(owner):
            hand_sum = sum(
                card_inst.get_value()
                for card_inst in owner.hands[self.hand_index]
            )
            next_card_inst = self.__library.peek()
            next_hand_sum = hand_sum + next_card_inst.get_value()

            if (
                next_hand_sum > 18 and
                next_hand_sum <= 21 and
                next_card_inst.corruption >= 0.5
            ):
                self.action_double(owner)

                break
            
            self.action_hit(owner)

            if self.can_split(owner):
                self.action_split(owner)

        self.action_stand(owner)
    #endregion


    #region can_*
    def can_hit(self, owner: Adversary | Player) -> bool:
        return sum(
            card_inst.get_value()
            for card_inst in owner.hands[self.hand_index]
        ) < (21 if isinstance(owner, Player) else owner.hand_threshold)
    
    def can_split(self, owner: Adversary | Player) -> bool:
        return (
            len(owner.hands[self.hand_index]) == 2 and
            owner.hands[self.hand_index][0].card.rank == owner.hands[self.hand_index][1].card.rank
        )

    def can_double(self, owner: Adversary | Player) -> bool:
        return self.can_hit(owner) and not owner.hands[self.hand_index].is_doubled
    
    def can_stand(self, owner: Adversary | Player) -> bool:
        return True
    #endregion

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
                card_instance.get_value() - 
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
            adversary_health,
            self.mood_effect.get_adversary_hit_threshold(card_instance)
        )

    