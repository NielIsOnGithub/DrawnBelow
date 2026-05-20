import discord

from modules.discord_modules.embeds import NarratorText
from modules.discord_modules.delve import DelveDataDict, DelveDataDictKey as DDDKey

class EndDelveChoice(discord.ui.View):
    def __init__(self, *, timeout: float | None = 180, delve_memory: DelveDataDict, dddkey: DDDKey):
        super().__init__(timeout=timeout)

        self.delve_memory = delve_memory
        self.dddkey = dddkey

    @discord.ui.button(label="*Terminate*", style=discord.ButtonStyle.red)
    async def button_callback(self, button, interaction):
        embed = NarratorText("You have *terminated*, but *The Dungeon* will ever remember...")
        await button.response.send_message(embed=embed)

        self.delve_memory.pop(self.dddkey)

    @discord.ui.button(label="*Sustain*", style=discord.ButtonStyle.green)
    async def button_callback_2(self, button, interaction):
        embed = NarratorText("You have *not terminated*, perhaps *The Dungeon* will do so for you...")
        await button.response.send_message(embed=embed)


class PlayerEncounterChoice(discord.ui.View):
    @discord.ui.button(label="*HIT*", style=discord.ButtonStyle.grey)
    async def button_callback(self, button, interaction):
        embed = NarratorText("...")
        await button.response.send_message(embed=embed)

    @discord.ui.button(label="*STAND*", style=discord.ButtonStyle.grey)
    async def button_callback2(self, button, interaction):
        embed = NarratorText("...")
        await button.response.send_message(embed=embed)

    @discord.ui.button(label="*SPLIT*", style=discord.ButtonStyle.grey)
    async def button_callback3(self, button, interaction):
        embed = NarratorText("...")
        await button.response.send_message(embed=embed)

    @discord.ui.button(label="*DOUBLE*", style=discord.ButtonStyle.grey)
    async def button_callback4(self, button, interaction):
        embed = NarratorText("...")
        await button.response.send_message(embed=embed)