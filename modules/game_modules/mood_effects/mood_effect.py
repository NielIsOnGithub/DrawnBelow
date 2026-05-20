class MoodEffect:
    name: str = "Neutral"

    def get_adversary_count(self, base: int) -> int:
        return base
    
    def get_adversary_hit_threshold(self, base: int = 18) -> int:
        return base

    def get_adversary_health(self, base: int) -> int:
        return base

    def get_player_health(self, base: int) -> int:
        return base

    def apply_healing_multiplier(self, amount: int) -> int:
        return amount
    
    def apply_damage_multiplier(self, amount: int) -> int:
        return amount