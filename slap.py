import os
import random

import aiohttp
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

kill_messages = [
    "eliminated",
    "destroyed",
    "finished",
    "annihilated",
]

slap_gifs = [
    "https://media.tenor.com/Ws6Dm1ZW_vMAAAAC/girl-slap.gif",
    "https://media.tenor.com/m6f7nN8FqQ8AAAAC/anime-slap.gif",
    "https://media.tenor.com/3St7a2R0E7kAAAAC/slap-anime.gif",
    "https://media.tenor.com/4qC6wH0m6wEAAAAC/anime-girl-slap.gif",
    "https://media.tenor.com/0xLrrp4fA7QAAAAC/slap.gif",
]

punch_gifs = [
    "https://media.tenor.com/fxkV4D7g7YQAAAAC/anime-punch.gif",
    "https://media.tenor.com/JM-6A7N6gYUAAAAC/punch-anime.gif",
    "https://media.tenor.com/6a42M7E8ptUAAAAC/punch.gif",
    "https://media.tenor.com/vWqL7QkHfmoAAAAC/anime-fight.gif",
    "https://media.tenor.com/M0h6N2O4m2QAAAAC/one-punch-man-punch.gif",
]

kick_gifs = [
    "https://media.tenor.com/0v5N7v8x2XwAAAAC/anime-kick.gif",
    "https://media.tenor.com/2i8h5v9P7gQAAAAC/kick-anime.gif",
    "https://media.tenor.com/4hJf1Hj4b1kAAAAC/roundhouse-kick.gif",
    "https://media.tenor.com/9m2j2m2h5mQAAAAC/anime-fight-kick.gif",
    "https://media.tenor.com/3n9t9n7l7oQAAAAC/kick.gif",
]

hug_gifs = [
    "https://media.tenor.com/3x63SNMKPogAAAAC/anime-hug.gif",
    "https://media.tenor.com/r21oQh2G0uIAAAAC/hug-anime.gif",
    "https://media.tenor.com/xI8X94Z_emgAAAAC/anime-couple-hug.gif",
    "https://media.tenor.com/2oQxM8n8YfYAAAAC/hug.gif",
    "https://media.tenor.com/4fR9h6h2J2MAAAAC/cute-hug.gif",
]

pat_gifs = [
    "https://media.tenor.com/L2y6w5f8w5QAAAAC/anime-head-pat.gif",
    "https://media.tenor.com/3X6R4N4l2oQAAAAC/headpat-anime.gif",
    "https://media.tenor.com/v6x2g6f3jXkAAAAC/pat-anime.gif",
    "https://media.tenor.com/5g2w3g7h9QIAAAAC/head-pat.gif",
    "https://media.tenor.com/8i9c6e5g4fQAAAAC/anime-pat.gif",
]

bite_gifs = [
    "https://media.tenor.com/0N7x8l9g5QkAAAAC/anime-bite.gif",
    "https://media.tenor.com/2h6x5s8d9fQAAAAC/bite-anime.gif",
    "https://media.tenor.com/4h5g6f7d8sQAAAAC/nibble-anime.gif",
    "https://media.tenor.com/6j7k8l9m0nQAAAAC/anime-love-bite.gif",
    "https://media.tenor.com/9a8s7d6f5gQAAAAC/bite.gif",
]

kiss_gifs = [
    "https://media.tenor.com/5Q0s4jvQfK8AAAAC/anime-kiss.gif",
    "https://media.tenor.com/2j8h4k6l9mQAAAAC/kiss-anime.gif",
    "https://media.tenor.com/8d7f6g5h4jQAAAAC/cute-kiss.gif",
    "https://media.tenor.com/1f2g3h4j5kQAAAAC/love-kiss.gif",
    "https://media.tenor.com/7h6g5f4d3sQAAAAC/kiss.gif",
]

poke_gifs = [
    "https://media.tenor.com/3m5n7b9v1cQAAAAC/anime-poke.gif",
    "https://media.tenor.com/6v5c4x3z2aQAAAAC/poke-anime.gif",
    "https://media.tenor.com/9z8x7c6v5bQAAAAC/poke.gif",
    "https://media.tenor.com/2b3n4m5k6jQAAAAC/annoying-poke.gif",
    "https://media.tenor.com/1a2s3d4f5gQAAAAC/poke-cute.gif",
]

kill_gifs = [
    "https://media.tenor.com/9A5M5dX4A9YAAAAC/anime-fight.gif",
    "https://media.tenor.com/7m8n9b0v1cQAAAAC/sword-anime.gif",
    "https://media.tenor.com/4f5g6h7j8kQAAAAC/battle-anime.gif",
    "https://media.tenor.com/2q3w4e5r6tQAAAAC/anime-attack.gif",
    "https://media.tenor.com/8y7u6i5o4pQAAAAC/final-blow.gif",
]

action_gif_endpoints = {
    "slap": "slap",
    "punch": "bonk",
    "kick": "kick",
    "hug": "hug",
    "pat": "pat",
    "bite": "bite",
    "kiss": "kiss",
    "poke": "poke",
    "kill": "kill",
}


async def fetch_action_gif(
    action_key: str,
    fallback_urls: list[str],
) -> str:
    endpoint = action_gif_endpoints.get(action_key)

    if endpoint:
        api_url = f"https://api.waifu.pics/sfw/{endpoint}"

        try:
            timeout = aiohttp.ClientTimeout(total=5)

            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.get(api_url) as response:
                    if response.status == 200:
                        data = await response.json()
                        gif_url = data.get("url")

                        if isinstance(gif_url, str) and gif_url.startswith("http"):
                            return gif_url
        except Exception:
            pass

    return random.choice(fallback_urls)


async def send_action_response(
    interaction: discord.Interaction,
    member: discord.Member,
    action_key: str,
    emoji: str,
    action_messages: list[str],
    gif_urls: list[str],
):
    description = (
        f"{emoji} {interaction.user.mention} "
        f"{random.choice(action_messages)} "
        f"{member.mention}!"
    )

    embed = discord.Embed(
        description=description,
        color=discord.Color.random()
    )

    gif_url = await fetch_action_gif(
        action_key=action_key,
        fallback_urls=gif_urls,
    )
    embed.set_image(url=gif_url)

    await interaction.response.send_message(embed=embed)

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
    await send_action_response(
        interaction=interaction,
        member=member,
        action_key="slap",
        emoji="👋",
        action_messages=slap_messages,
        gif_urls=slap_gifs,
    )

@app_commands.command(
    name="punch",
    description="Punch someone!"
)
async def punch(
    interaction: discord.Interaction,
    member: discord.Member
):
    await send_action_response(
        interaction=interaction,
        member=member,
        action_key="punch",
        emoji="🥊",
        action_messages=punch_messages,
        gif_urls=punch_gifs,
    )

@app_commands.command(
    name="kick",
    description="Kick someone!"
)
async def kick(
    interaction: discord.Interaction,
    member: discord.Member
):
    await send_action_response(
        interaction=interaction,
        member=member,
        action_key="kick",
        emoji="🦵",
        action_messages=kick_messages,
        gif_urls=kick_gifs,
    )

@app_commands.command(
    name="hug",
    description="Hug someone!"
)
async def hug(
    interaction: discord.Interaction,
    member: discord.Member
):
    await send_action_response(
        interaction=interaction,
        member=member,
        action_key="hug",
        emoji="🤗",
        action_messages=hug_messages,
        gif_urls=hug_gifs,
    )

@app_commands.command(
    name="pat",
    description="Pat someone!"
)
async def pat(
    interaction: discord.Interaction,
    member: discord.Member
):
    await send_action_response(
        interaction=interaction,
        member=member,
        action_key="pat",
        emoji="🖐️",
        action_messages=pat_messages,
        gif_urls=pat_gifs,
    )

@app_commands.command(
    name="bite",
    description="Bite someone!"
)
async def bite(
    interaction: discord.Interaction,
    member: discord.Member
):
    await send_action_response(
        interaction=interaction,
        member=member,
        action_key="bite",
        emoji="🦷",
        action_messages=bite_messages,
        gif_urls=bite_gifs,
    )

@app_commands.command(
    name="kiss",
    description="Kiss someone!"
)
async def kiss(
    interaction: discord.Interaction,
    member: discord.Member
):
    await send_action_response(
        interaction=interaction,
        member=member,
        action_key="kiss",
        emoji="💋",
        action_messages=kiss_messages,
        gif_urls=kiss_gifs,
    )

@app_commands.command(
    name="poke",
    description="Poke someone!"
)
async def poke(
    interaction: discord.Interaction,
    member: discord.Member
):
    await send_action_response(
        interaction=interaction,
        member=member,
        action_key="poke",
        emoji="👉",
        action_messages=poke_messages,
        gif_urls=poke_gifs,
    )

@app_commands.command(
    name="kill",
    description="Kill someone!"
)
async def kill(
    interaction: discord.Interaction,
    member: discord.Member
):
    await send_action_response(
        interaction=interaction,
        member=member,
        action_key="kill",
        emoji="☠️",
        action_messages=kill_messages,
        gif_urls=kill_gifs,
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
bot.tree.add_command(kill)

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
