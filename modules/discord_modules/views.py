import discord

from modules.discord_modules.embeds import NarratorText, DungeonText
from modules.discord_modules.delve_data_dict import DelveDataDict, DelveDataDictKey as DDDKey

from modules.game_modules.delve import Delve

class EndDelveChoice(discord.ui.View):
    def __init__(self, *, timeout: float | None = 180, delve_memory: DelveDataDict, dddkey: DDDKey):
        super().__init__(timeout=timeout)

        self.delve_memory = delve_memory
        self.dddkey = dddkey

    @discord.ui.button(label="Terminate", style=discord.ButtonStyle.red)
    async def button_callback(self, button, interaction):
        embed = NarratorText("You have *terminated*, but *The Dungeon* will ever remember...")
        await button.response.send_message(embed=embed)

        self.delve_memory.pop(self.dddkey)

    @discord.ui.button(label="Sustain", style=discord.ButtonStyle.green)
    async def button_callback_2(self, button, interaction):
        embed = NarratorText("You have *not terminated*, perhaps *The Dungeon* will do so for you...")
        await button.response.send_message(embed=embed)


class NextEncounterChoice(discord.ui.View):
    def __init__(self, *, timeout: float | None = 180, delve: Delve):
        super().__init__(timeout=timeout)

        self.delve = delve

    @discord.ui.button(label="NEXT ENCOUNTER", style=discord.ButtonStyle.green)
    async def next_encounter_callback(self, interaction, button):
        self.delve.begin_encounter()


class PlayerEncounterChoice(discord.ui.View):
    def __init__(self, *, timeout: float | None = 180, delve: Delve, can_hit: bool, can_split: bool, can_double: bool, can_stand: bool):
        super().__init__(timeout=timeout)

        self.delve = delve

        self.hit_callback.disabled = not can_hit
        self.hit_callback.style = discord.ButtonStyle.green if can_hit else discord.ButtonStyle.grey

        self.double_callback.disabled = not can_double
        self.double_callback.style = discord.ButtonStyle.green if can_double else discord.ButtonStyle.grey

        self.split_callback.disabled = not can_split
        self.split_callback.style = discord.ButtonStyle.green if can_split else discord.ButtonStyle.grey

        self.stand_callback.disabled = not can_stand
        self.stand_callback.style = discord.ButtonStyle.green if can_stand else discord.ButtonStyle.grey

    @staticmethod
    async def respond(delve: Delve, interaction: discord.Interaction | discord.Thread, *, stand: bool = False):
        embed = DungeonText(f"Chapter {delve.chapter}").set_encounter_text(delve.encounter)

        view: discord.ui.View
        if not stand:
            player = delve.encounter.player
            view = PlayerEncounterChoice(
                delve=delve,
                can_hit=delve.encounter.can_hit(player),
                can_split=delve.encounter.can_split(player),
                can_double=delve.encounter.can_double(player),
                can_stand=delve.encounter.can_stand(player),
            )
        else:
            view = NextEncounterChoice(delve=delve)

        if isinstance(interaction, discord.Interaction):
            await interaction.response.edit_message(
                embed=embed, 
                view=view
            )

            return

        await interaction.send(embed=embed, view=view)

    @discord.ui.button(label="HIT")
    async def hit_callback(self, interaction, button):
        self.delve.encounter.action_hit(
            self.delve.encounter.player
        )

        await self.respond(self.delve, interaction)
        

    @discord.ui.button(label="DOUBLE")
    async def double_callback(self, interaction, button):
        self.delve.encounter.action_double(
            self.delve.encounter.player
        )

        await self.respond(self.delve, interaction, stand=True)

    @discord.ui.button(label="SPLIT")
    async def split_callback(self, interaction, button):
        self.delve.encounter.action_split(
            self.delve.encounter.player
        )

        await self.respond(self.delve, interaction)

    @discord.ui.button(label="STAND")
    async def stand_callback(self, interaction, button):
        self.delve.encounter.action_stand(
            self.delve.encounter.player
        )

        await self.respond(self.delve, interaction, stand=True)