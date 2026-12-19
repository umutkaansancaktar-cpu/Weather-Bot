import pyttsx3
import requests
import discord
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
def get_weather(city):
    url = f"https://wttr.in/{city}?format=%C+%t"
    response = requests.get(url)
    return response.text
@bot.command()
async def weather(ctx, *, city: str):
    weather_info = get_weather(city)
    await ctx.send(f"hava durumu: {weather_info}")
    speak(f"hava durumu: {weather_info}")
bot.run('your_discord_bot_token_here')