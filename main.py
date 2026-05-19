import discord
from discord.ext import commands
from discord import app_commands

from __config import GUILD_ID, TOKEN

class Client(commands.Bot):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True

        super().__init__(command_prefix="!", intents=intents)

        self.GUILD = discord.Object(id=GUILD_ID)

    async def on_ready(self):
        print(f"{self.user} has logged on.")

        try:
            synced = await self.tree.sync(guild=self.GUILD)
            print(f"Synced {len(synced)} command{'s' if len(synced) else ''} to guild {self.GUILD.id}")
        except Exception as e:
            print("Error syncing commands: {e}")



client = Client()

@client.tree.command(
    name="delve",
    description="The Dungeon awaits you...",
    guild=client.GUILD
)
async def beginDelve(interaction: discord.Interaction, seed: str | None = None):
    await interaction.response.send_message(
        f"*The Dungeon* has responded, {interaction.user.name}. May your ante be none."
    )

client.run(TOKEN)