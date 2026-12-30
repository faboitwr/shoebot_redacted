from discord.ext import commands
import discord

from app_run import app, init

# Discord bot details REDACTED

bot_token = None
channel_ = None

bot = commands.Bot(command_prefix = "!", intents = discord.Intents.all())

init()

shoestate = app("shoebase.db")

@bot.event
async def on_ready():
    #print("Test.")
    channel = bot.get_channel(channel_)
    await channel.send(f"```\n{shoestate}\n```")
    await bot.close()

bot.run(bot_token)