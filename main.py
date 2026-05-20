import discord
from discord.ext import commands
from discord import app_commands
from random import randint

from __config import GUILD_ID, TOKEN

from modules.game_modules.delve import Delve

from modules.discord_modules.delve import DelveDataDict, DelveDataDictKey as DDDKey, DelveDataDictValue as DDDValue
from modules.discord_modules.embeds import NarratorText, DungeonText
from modules.discord_modules.views import EndDelveChoice, PlayerEncounterChoice


class Client(commands.Bot):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True

        super().__init__(command_prefix="!", intents=intents)

        self.GUILD = discord.Object(id=GUILD_ID)

        self.delve_memory: DelveDataDict = {}

    async def on_ready(self):
        print(f"{self.user} has logged on.")

        try:
            synced = await self.tree.sync(guild=self.GUILD)
            print(f"Synced {len(synced)} command{'s' if len(synced) else ''} to guild {self.GUILD.id}")
        except Exception as e:
            print(f"Error syncing commands: {e}")


client = Client()


@client.tree.command(
    name="delve",
    description="*The Dungeon* awaits you...",
    guild=client.GUILD
)
async def beginDelve(interaction: discord.Interaction, *, seed: str = "", is_private: bool = False):
    dddkey = DDDKey(interaction.user.id)

    if client.delve_memory.get(dddkey) is not None:
        embed = NarratorText(f"*The Dungeon* forbade, {interaction.user.name}. *Terminate* your other, so again may you begin...")
        await interaction.response.send_message(embed=embed)
        
        return
    if not isinstance(interaction.channel, discord.TextChannel):
        embed = NarratorText(f"*The Dungeon* forbade, {interaction.user.name}. A more suitable channel is elsewhere...")
        await interaction.response.send_message(embed=embed)

        return

    if seed == "":
        seed = str(randint(0, 999999999999999))

    embed = NarratorText(f"*The Dungeon* has responded, {interaction.user.name}. May your ante be none.")
    await interaction.response.send_message(embed=embed)

    thread = await interaction.channel.create_thread(
        name=f"The Dungeon -- {interaction.user.name}'s Run",
        type=discord.ChannelType.private_thread if is_private else discord.ChannelType.public_thread
    )

    delve = Delve(seed)

    dddvalue = DDDValue(
        thread.id, delve
    )
    client.delve_memory[dddkey] = dddvalue

    delve.begin_encounter()

    thread_embed = DungeonText(f"Chapter {delve.chapter}")
    thread_embed.add_field(
        name="**Mood**",
        value=delve.encounter.mood_to_discord_str(),
        inline=False
    )
    thread_embed.add_field(
        name="**Adversaries**",
        value=delve.encounter.adversaries_to_discord_str(),
        inline=False
    )
    thread_embed.add_field(
        name="**You**",
        value="...",
        inline=False
    )

    thread_view = PlayerEncounterChoice()

    await thread.send(embed=thread_embed, view=thread_view)

    







@client.tree.command(
    name="terminate",
    description="*The Dungeon* forgets you not...",
    guild=client.GUILD
)
async def endDelve(interaction: discord.Interaction):
    dddkey = DDDKey(interaction.user.id)

    if client.delve_memory.get(dddkey) is None:
        embed = NarratorText(f"What is there to *terminate*, {interaction.user.name}, if you have yet begun?")
        await interaction.response.send_message(embed=embed)
        
        return
    
    embed = NarratorText(f"To *terminate*, {interaction.user.name}, is a heavy ask. Are you certain?")
    await interaction.response.send_message(
        embed=embed,
        view=EndDelveChoice(
            delve_memory=client.delve_memory,
            dddkey=DDDKey(interaction.user.id)
        )
    )
    




client.run(TOKEN)