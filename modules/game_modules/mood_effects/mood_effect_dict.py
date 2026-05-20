from modules.game_modules.card import Suit
from modules.game_modules.mood_effects.mood_effect import *

MOOD_EFFECTS: dict[tuple[Suit, Suit], MoodEffect] = {
    (Suit.HEART, Suit.HEART): MoodEffect(),
    (Suit.HEART, Suit.DIAMOND): MoodEffect(),
    (Suit.HEART, Suit.SPADE): MoodEffect(),
    (Suit.HEART, Suit.CLUB): MoodEffect(),
    (Suit.DIAMOND, Suit.HEART): MoodEffect(),
    (Suit.DIAMOND, Suit.DIAMOND): MoodEffect(),
    (Suit.DIAMOND, Suit.SPADE): MoodEffect(),
    (Suit.DIAMOND, Suit.CLUB): MoodEffect(),
    (Suit.SPADE, Suit.HEART): MoodEffect(),
    (Suit.SPADE, Suit.DIAMOND): MoodEffect(),
    (Suit.SPADE, Suit.SPADE): MoodEffect(),
    (Suit.SPADE, Suit.CLUB): MoodEffect(),
    (Suit.CLUB, Suit.HEART): MoodEffect(),
    (Suit.CLUB, Suit.DIAMOND): MoodEffect(),
    (Suit.CLUB, Suit.SPADE): MoodEffect(),
    (Suit.CLUB, Suit.CLUB): MoodEffect(),
}