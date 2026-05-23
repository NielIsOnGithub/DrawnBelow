from modules.game_modules.card import Rank, Suit
from modules.game_modules.encounter import Encounter
from modules.game_modules.card_instance import CardInstance

TO_STR: dict[Rank | Suit, str] = {
    Suit.HEART: "♥",
    Suit.DIAMOND: "♦",
    Suit.SPADE: "♠",
    Suit.CLUB: "♣",

    Rank.ACE: "A",
    Rank.TWO: "2",
    Rank.THREE: "3",
    Rank.FOUR: "4",
    Rank.FIVE: "5",
    Rank.SIX: "6",
    Rank.SEVEN: "7",
    Rank.EIGHT: "8",
    Rank.NINE: "9",
    Rank.TEN: "10",
    Rank.JACK: "J",
    Rank.QUEEN: "Q",
    Rank.KING: "K",
}

def card_instance_to_str(card_instance: CardInstance) -> str:
    if card_instance.is_revealed:
        suit, rank = card_instance.card.suit, card_instance.card.rank

        return f"[{TO_STR[rank]} {TO_STR[suit]}]"
    
    return "[? ?]"

def encounter_to_str(encounter: Encounter) -> tuple[str, str, str]:
    primary_mood, secondary_mood = encounter.mood
    mood_str = f"({TO_STR[primary_mood]}/{TO_STR[secondary_mood]}) {encounter.mood_effect.name}"

    adversaries_str = "\n".join(
        f"{adv.source.card.rank.name} of {adv.source.card.suit.name}S -- HP: {adv.health}\n" + "\n".join(
            f"\\>{"\\>" if i == encounter.hand_index else ""} " + " ".join(
                card_instance_to_str(card_inst)
                for card_inst in hand
            ) + (" (x2)" if hand.is_doubled else "")
            for i, hand in enumerate(adv.hands)
        )
        for adv in encounter.adversaries
    )

    player_str = "\n".join(
        f"\\>{"\\>" if i == encounter.hand_index else ""} " + " ".join(
            card_instance_to_str(card_inst)
            for card_inst in hand
        ) + (" (x2)" if hand.is_doubled else "")
        for i, hand in enumerate(encounter.player.hands)
    )
    
    return mood_str, adversaries_str, player_str