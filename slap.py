import os
import random

import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

if not TOKEN:
    raise ValueError("DISCORD_TOKEN not found in .env file")

intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

slap_messages = [
    "slapped",
    "smacked",
    "whacked",
    "bonked",
]

punch_messages = [
    "punched",
    "socked",
    "decked",
    "uppercut",
]

kick_messages = [
    "kicked",
    "booted",
    "drop-kicked",
    "roundhouse kicked",
]


@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash commands.")
    except Exception as e:
        print(f"Failed to sync commands: {e}")

    print(f"Logged in as {bot.user} ({bot.user.id})")


@app_commands.command(name="slap", description="Slap someone!")
async def slap(interaction: discord.Interaction, member: discord.Member):
    action = random.choice(slap_messages)
    await interaction.response.send_message(
        f"👋 {interaction.user.mention} {action} {member.mention}!"
    )


@app_commands.command(name="punch", description="Punch someone!")
async def punch(interaction: discord.Interaction, member: discord.Member):
    action = random.choice(punch_messages)
    await interaction.response.send_message(
        f"🥊 {interaction.user.mention} {action} {member.mention}!"
    )


@app_commands.command(name="kick", description="Kick someone!")
async def kick(interaction: discord.Interaction, member: discord.Member):
    action = random.choice(kick_messages)
    await interaction.response.send_message(
        f"🦵 {interaction.user.mention} {action} {member.mention}!"
    )


bot.tree.add_command(slap)
bot.tree.add_command(punch)
bot.tree.add_command(kick)

bot.run(TOKEN)