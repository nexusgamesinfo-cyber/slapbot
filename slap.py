import os
import random

import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv

# -------------------------
# Load .env
# -------------------------
load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
STATUS_TEXT = os.getenv(
    "STATUS_TEXT",
    "Having fun with slash commands!"
)

if not TOKEN:
    raise ValueError("DISCORD_TOKEN not found in .env")

# -------------------------
# Bot Setup
# -------------------------
intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

# -------------------------
# Action Messages
# -------------------------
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

hug_messages = [
    "hugged",
    "squeezed",
    "wrapped their arms around",
]

pat_messages = [
    "patted",
    "gently patted",
    "gave head pats to",
]

bite_messages = [
    "bit",
    "nibbled on",
    "chomped",
]

kiss_messages = [
    "kissed",
    "smooched",
    "gave a kiss to",
]

poke_messages = [
    "poked",
    "annoyed",
    "repeatedly poked",
]

# -------------------------
# Ready Event
# -------------------------
@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash commands.")
    except Exception as e:
        print(f"Sync failed: {e}")

    await bot.change_presence(
        activity=discord.CustomActivity(
            name=STATUS_TEXT
        )
    )

    print(f"Logged in as {bot.user}")
    print(f"Bot ID: {bot.user.id}")

# -------------------------
# Fun Commands
# -------------------------
@app_commands.command(
    name="slap",
    description="Slap someone!"
)
async def slap(
    interaction: discord.Interaction,
    member: discord.Member
):
    await interaction.response.send_message(
        f"👋 {interaction.user.mention} "
        f"{random.choice(slap_messages)} "
        f"{member.mention}!"
    )

@app_commands.command(
    name="punch",
    description="Punch someone!"
)
async def punch(
    interaction: discord.Interaction,
    member: discord.Member
):
    await interaction.response.send_message(
        f"🥊 {interaction.user.mention} "
        f"{random.choice(punch_messages)} "
        f"{member.mention}!"
    )

@app_commands.command(
    name="kick",
    description="Kick someone!"
)
async def kick(
    interaction: discord.Interaction,
    member: discord.Member
):
    await interaction.response.send_message(
        f"🦵 {interaction.user.mention} "
        f"{random.choice(kick_messages)} "
        f"{member.mention}!"
    )

@app_commands.command(
    name="hug",
    description="Hug someone!"
)
async def hug(
    interaction: discord.Interaction,
    member: discord.Member
):
    await interaction.response.send_message(
        f"🤗 {interaction.user.mention} "
        f"{random.choice(hug_messages)} "
        f"{member.mention}!"
    )

@app_commands.command(
    name="pat",
    description="Pat someone!"
)
async def pat(
    interaction: discord.Interaction,
    member: discord.Member
):
    await interaction.response.send_message(
        f"🖐️ {interaction.user.mention} "
        f"{random.choice(pat_messages)} "
        f"{member.mention}!"
    )

@app_commands.command(
    name="bite",
    description="Bite someone!"
)
async def bite(
    interaction: discord.Interaction,
    member: discord.Member
):
    await interaction.response.send_message(
        f"🦷 {interaction.user.mention} "
        f"{random.choice(bite_messages)} "
        f"{member.mention}!"
    )

@app_commands.command(
    name="kiss",
    description="Kiss someone!"
)
async def kiss(
    interaction: discord.Interaction,
    member: discord.Member
):
    await interaction.response.send_message(
        f"💋 {interaction.user.mention} "
        f"{random.choice(kiss_messages)} "
        f"{member.mention}!"
    )

@app_commands.command(
    name="poke",
    description="Poke someone!"
)
async def poke(
    interaction: discord.Interaction,
    member: discord.Member
):
    await interaction.response.send_message(
        f"👉 {interaction.user.mention} "
        f"{random.choice(poke_messages)} "
        f"{member.mention}!"
    )

# -------------------------
# Random Commands
# -------------------------
@app_commands.command(
    name="coinflip",
    description="Flip a coin"
)
async def coinflip(
    interaction: discord.Interaction
):
    result = random.choice(
        ["Heads", "Tails"]
    )

    await interaction.response.send_message(
        f"🪙 Coin landed on **{result}**"
    )

@app_commands.command(
    name="roll",
    description="Roll a dice"
)
async def roll(
    interaction: discord.Interaction
):
    result = random.randint(1, 6)

    await interaction.response.send_message(
        f"🎲 You rolled a **{result}**"
    )

@app_commands.command(
    name="8ball",
    description="Ask the magic 8-ball"
)
@app_commands.describe(
    question="Your question"
)
async def eightball(
    interaction: discord.Interaction,
    question: str
):
    answers = [
        "Yes",
        "No",
        "Definitely",
        "Very likely",
        "Maybe",
        "Ask again later",
        "Absolutely not",
        "Without a doubt",
        "I don't think so",
        "100% yes",
    ]

    await interaction.response.send_message(
        f"**Question:** {question}\n"
        f"**Answer:** {random.choice(answers)}"
    )

# -------------------------
# Utility Commands
# -------------------------
@app_commands.command(
    name="ping",
    description="Check bot latency"
)
async def ping(
    interaction: discord.Interaction
):
    latency = round(
        bot.latency * 1000
    )

    await interaction.response.send_message(
        f"Pong! `{latency}ms`"
    )

@app_commands.command(
    name="avatar",
    description="View a user's avatar"
)
async def avatar(
    interaction: discord.Interaction,
    member: discord.Member = None
):
    member = member or interaction.user

    embed = discord.Embed(
        title=f"{member.name}'s Avatar",
        color=discord.Color.blurple()
    )

    embed.set_image(
        url=member.display_avatar.url
    )

    await interaction.response.send_message(
        embed=embed
    )

@app_commands.command(
    name="userinfo",
    description="View information about a user"
)
async def userinfo(
    interaction: discord.Interaction,
    member: discord.Member = None
):
    member = member or interaction.user

    embed = discord.Embed(
        title=f"{member}",
        color=discord.Color.green()
    )

    embed.add_field(
        name="User ID",
        value=member.id,
        inline=False
    )

    embed.add_field(
        name="Joined Server",
        value=member.joined_at.strftime(
            "%d/%m/%Y"
        ) if member.joined_at else "Unknown",
        inline=False
    )

    embed.set_thumbnail(
        url=member.display_avatar.url
    )

    await interaction.response.send_message(
        embed=embed
    )

@app_commands.command(
    name="serverinfo",
    description="View server information"
)
async def serverinfo(
    interaction: discord.Interaction
):
    guild = interaction.guild

    embed = discord.Embed(
        title=guild.name,
        color=discord.Color.orange()
    )

    embed.add_field(
        name="Members",
        value=guild.member_count,
        inline=True
    )

    embed.add_field(
        name="Server ID",
        value=guild.id,
        inline=True
    )

    if guild.icon:
        embed.set_thumbnail(
            url=guild.icon.url
        )

    await interaction.response.send_message(
        embed=embed
    )

# -------------------------
# Register Commands
# -------------------------
bot.tree.add_command(slap)
bot.tree.add_command(punch)
bot.tree.add_command(kick)
bot.tree.add_command(hug)
bot.tree.add_command(pat)
bot.tree.add_command(bite)
bot.tree.add_command(kiss)
bot.tree.add_command(poke)

bot.tree.add_command(coinflip)
bot.tree.add_command(roll)
bot.tree.add_command(eightball)

bot.tree.add_command(ping)
bot.tree.add_command(avatar)
bot.tree.add_command(userinfo)
bot.tree.add_command(serverinfo)

# -------------------------
# Run Bot
# -------------------------
bot.run(TOKEN)
