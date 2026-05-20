from datetime import datetime
from typing import Any

import discord
from discord.ext import commands
from discord import app_commands, User, Member
from dataclasses import dataclass
from __config import GUILD_ID, TOKEN
from random import randint
from modules.delve import Delve

@dataclass
class DelveData:
    delve: Delve

class NarratorText(discord.Embed):
    def __init__(self, description: str):
        super().__init__(color=discord.Colour.dark_purple(), title="*The Narrator*", description=description)

class Client(commands.Bot):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True

        super().__init__(command_prefix="!", intents=intents)

        self.GUILD = discord.Object(id=GUILD_ID)

        self.delve_memory: dict[int, DelveData] = {}

    async def on_ready(self):
        print(f"{self.user} has logged on.")

        try:
            synced = await self.tree.sync(guild=self.GUILD)
            print(f"Synced {len(synced)} command{'s' if len(synced) else ''} to guild {self.GUILD.id}")
        except Exception as e:
            print(f"Error syncing commands: {e}")

    def begin_delve(self, member_id: int, seed: str):
        delve_data = DelveData(Delve(seed))
        self.delve_memory[member_id] = delve_data



client = Client()


@client.tree.command(
    name="delve",
    description="*The Dungeon* awaits you...",
    guild=client.GUILD
)
async def beginDelve(interaction: discord.Interaction, seed: str = ""):
    if client.delve_memory.get(interaction.user.id) is not None:
        embed = NarratorText(f"*The Dungeon* forbade, {interaction.user.name}. *Terminate* your other, so again may you begin...")
        await interaction.response.send_message(embed=embed)
        
        return

    if seed == "":
        seed = str(randint(0, 999999999999))

    embed = NarratorText(f"*The Dungeon* has responded, {interaction.user.name}. May your ante be none.")
    await interaction.response.send_message(embed=embed)

    client.begin_delve(interaction.user.id, seed)


class EndDelveChoice(discord.ui.View):
    @discord.ui.button(label="*Terminate*", style=discord.ButtonStyle.red)
    async def button_callback(self, button, interaction):
        embed = NarratorText("You have *terminated*, but *The Dungeon* will ever remember...")
        await button.response.send_message(embed=embed)

        client.delve_memory[interaction.user.id]

    @discord.ui.button(label="*Terminate*", style=discord.ButtonStyle.red)
    async def button_callback_2(self, button, interaction):
        embed = NarratorText("You have *not terminated*, perhaps *The Dungeon* will do so for you...")
        await button.response.send_message(embed=embed)

@client.tree.command(
    name="terminate",
    description="*The Dungeon* forgets you not...",
    guild=client.GUILD
)
async def endDelve(interaction: discord.Interaction):
    if client.delve_memory.get(interaction.user.id) is None:
        embed = NarratorText(f"What is there to *terminate*, {interaction.user.name}, if you have yet begun?")
        await interaction.response.send_message(embed=embed)
        
        return
    
    embed = NarratorText(f"To *terminate*, {interaction.user.name}, is a heavy ask. Are you certain?")
    await interaction.response.send_message(embed=embed)
    await interaction.response.send_message(view=EndDelveChoice())
    




client.run(TOKEN)