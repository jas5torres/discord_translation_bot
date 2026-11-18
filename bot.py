from database.db import initialize_database

import os
import discord
from discord.ext import commands

from database.db import(
    initialize_database,
    set_preferred_language,
    get_preferred_language
)

#Initialize the DB
initialize_database()

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)
#Config. discord bot
@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Bot is online as {bot.user}")
    print("Slash Commands have been synced.")

#Set users pref. language
@bot.tree.command(
    name="set_language",
    description = "Set your preferred language for translations."
)
async def set_language(interaction: discord.Interaction, language: str):
    user_id = interaction.user.id
    set_preferred_language(user_id, language)
    await interaction.response.send_message(
        f"Your preferred language has been set to {language}.",
        ephemeral=True)
#Retrieve users pref. language
@bot.tree.command(
    name="my_language",
    description = "Get your preferred language for translations."
)
async def my_language(interaction: discord.Interaction):
    user_id = interaction.user.id
    language = get_preferred_language(user_id)
    if language:
        message = f"Your preferred language is {language}."
    else:
        message = "You have not set a preferred language yet."
    await interaction.response.send_message(message, ephemeral=True)
#Start bot using environment variable
token = os.getenv("DISCORD_BOT_TOKEN")
if not token:
    raise RuntimeError("DISCORD_BOT_TOKEN environment variable not set.")
bot.run(token)