import discord

class DungeonText(discord.Embed):
    def __init__(self, description: str):
        super().__init__(color=discord.Colour.darker_gray(), title="*The Dungeon*", description=description)

class NarratorText(discord.Embed):
    def __init__(self, description: str):
        super().__init__(color=discord.Colour.dark_purple(), title="*The Narrator*", description=description)