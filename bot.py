import os
import random

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD = discord.Object(id=int(os.getenv("GUILD_ID")))


class MiBot(commands.Bot):
    def __init__(self):
        super().__init__(
            command_prefix=commands.when_mentioned,
            intents=discord.Intents.default(),
        )

    async def setup_hook(self):
        self.tree.copy_global_to(guild=GUILD)
        await self.tree.sync(guild=GUILD)

bot = MiBot()


@bot.event
async def on_ready():
    print(f"Conectado como {bot.user}")


@bot.tree.command(description="Comprueba que el bot responde")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong!")


@bot.tree.command(description="Te saluda")
async def hola(interaction: discord.Interaction):
    nombre = interaction.user.display_name
    await interaction.response.send_message(f"Hola, {nombre}!")


@bot.tree.command(description="Tira un dado de 6 caras")
async def dado(interaction: discord.Interaction):
    numero = random.randint(1, 6)
    await interaction.response.send_message(f"Salió: {numero}!")


@bot.tree.command(description="Lanza una moneda")
async def moneda(interaction: discord.Interaction):
    resultado = random.choice(["Cara", "Cruz"])
    await interaction.response.send_message(resultado)


bot.run(TOKEN)