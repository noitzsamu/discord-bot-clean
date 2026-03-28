import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()
TOKEN = os.getenv("TOKEN")

# Intents necesarios
intents = discord.Intents.all()

# Crear bot con prefijo !
bot = commands.Bot(command_prefix="!", intents=intents)

# Evento cuando el bot enciende
@bot.event
async def on_ready():
    print(f"✅ Bot conectado como {bot.user}")
    print("🚀 El bot está listo!")

# Comando ping (prueba)
@bot.command()
async def ping(ctx):
    latency = round(bot.latency * 1000)
    await ctx.send(f"🏓 Pong! {latency}ms")

# Comando hola
@bot.command()
async def hola(ctx):
    await ctx.send(f"Hola {ctx.author.mention} 👋")

# Manejo de errores básico
@bot.event
async def on_command_error(ctx, error):
    await ctx.send("❌ Error al ejecutar el comando.")

# Ejecutar bot
bot.run(TOKEN)