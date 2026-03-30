import discord
from discord.ext import commands

# Configuración de intents
intents = discord.Intents.default()
intents.message_content = True

# Inicialización del bot
bot = commands.Bot(command_prefix="$", intents=intents)

# Datos
RECICLABLES = {
    "papel", "carton", "vidrio", "plastico", "metal",
    "aluminio", "botellas", "latas", "lata", "periodicos", "botella"
}

NO_RECICLABLES = {
    "comida", "electronicos", "ropa", "muebles",
    "medicamentos", "pilas", "pila", "baterias", "bateria"
}

# Eventos
@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")

# Comandos
@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

@bot.command()
async def pong(ctx):
    await ctx.send("Ping!")

@bot.command()
async def hola(ctx):
    await ctx.send("Hola! ¿Cómo estás?")

@bot.command()
async def objeto_reciclable(ctx, *, item: str):
    item = item.lower()

    if item in RECICLABLES:
        mensaje = f"{item.capitalize()} es reciclable."
    elif item in NO_RECICLABLES:
        mensaje = f"{item.capitalize()} no es reciclable."
    else:
        mensaje = "No tengo información sobre ese ítem."

    await ctx.send(mensaje)

# Ejecutar bot
bot.run("TOKEN")