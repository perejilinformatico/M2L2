import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event 
async def on_ready():
    print(f"El bot esta listo y conectado como {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

@bot.command()
async def pong(ctx):
    await ctx.send("Ping!")

@bot.command()
async def hola(ctx):
    await ctx.send("Hola! ¿Como estas?")

@bot.command()
async def objeto_reciclable(ctx, item: str):
    reciclables = ["Papel", "Carton", "Vidrio", "Plastico", "Metal", "Aluminio", "Botellas", "Latas", "Lata", "Periodicos", "Botella"]
    no_reciclables = ["Comida", "Electronicos", "Ropa", "Muebles", "Medicamentos", "Pilas", "Pila", "Baterias", "Bateria"]

    item = item.capitalize()

    if item in reciclables:
        await ctx.send(f"{item} es reciclable.")
    elif item in no_reciclables:
        await ctx.send(f"{item} no es reciclable")
    else:
        await ctx.send("No tengo informacion sobre ese item")

bot.run("Token")