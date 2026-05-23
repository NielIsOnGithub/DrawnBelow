import discord

from modules.game_modules.encounter import Encounter
from modules.discord_modules.stringify import encounter_to_str

class DungeonText(discord.Embed):
    def __init__(self, description: str):
        super().__init__(color=discord.Colour.darker_gray(), title="*The Dungeon*", description=description)

    def set_encounter_text(self, encounter: Encounter) -> 'DungeonText':
        mood_str, adversaries_str, player_str = encounter_to_str(encounter)

        self.add_field(
            name="**Mood**",
            value=mood_str,
            inline=False
        )
        self.add_field(
            name="**Adversaries**",
            value=adversaries_str,
            inline=False
        )
        self.add_field(
            name=f"**You** -- HP: {encounter.player.health}",
            value=player_str,
            inline=False
        )

        return self

class NarratorText(discord.Embed):
    def __init__(self, description: str):
        super().__init__(color=discord.Colour.dark_purple(), title="*The Narrator*", description=description)