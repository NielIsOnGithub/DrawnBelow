from modules.game_modules.card_instance import CardInstance

class MoodEffect:
    name: str = "Neutral"

    def get_adversary_count(self, base: int) -> int:
        return base
    
    def get_adversary_hit_threshold(self, card_inst: CardInstance) -> int:
        return 18

    def get_adversary_health(self, base: int) -> int:
        return base

    def apply_healing_multiplier(self, amount: int) -> int:
        return amount
    
    def apply_damage_multiplier(self, amount: int) -> int:
        return amount
    
    def should_hit(self): return True
    def should_double(self): return True
    def should_split(self): return True