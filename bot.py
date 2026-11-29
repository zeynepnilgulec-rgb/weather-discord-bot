import discord
from discord.ext import commands
from config import TOKEN
import requests
import pyttsx3

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents= intents)

def get_weather(city):
    url = f"https://wttr.in/{city}?format=%C+%t"
    response = requests.get(url)
    if response.status_code == 200:
        return response.text.strip()
    else:
        return "Bir hata ile karsilastik, lütfen daha sonra deneyin."

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

@bot.command()
async def start(ctx):
    await ctx.send("Merhaba ben bir hava durumu botuyum, !weather<city> ile hava durumunu bilgilerini alabilirsiniz.")

@bot.command()
async def weather(ctx, city:str ):
    weather_info = get_weather(city)
    await ctx.send(weather_info)
    speak(weather_info)

bot.run(TOKEN)