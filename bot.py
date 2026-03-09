import discord
from discord.ext import commands
import datetime
import yt_dlp
import random
import requests
import os

# --- CONFIGURACIÓN DE INTENTS ---
intents = discord.Intents.default()
intents.message_content = True

# --- CREAR BOT CON PREFIJO $ ---
bot = commands.Bot(command_prefix="$", intents=intents)

@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')

# --- COMANDOS SIMPLES ---
@bot.command()
async def hello(ctx):
    await ctx.send("Hola!")

@bot.command()
async def bye(ctx):
    await ctx.send("Adiós 🙂")

@bot.command()
async def como_estas(ctx):
    await ctx.send("Bien, gracias por preguntar.")

@bot.command()
async def joke(ctx):
    await ctx.send("¿Por qué los carpinteros nunca se estresan? Porque siempre encuentran una solución a mano")

# --- COMANDOS DE IMÁGENES LOCALES ---
@bot.command()
async def animales(ctx):
    # Asegúrate de que esta carpeta exista
    img_name = random.choice(os.listdir('Bot Python Pro M1 Y M2/animal'))
    with open(f'Bot Python Pro M1 Y M2/animal/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def programacion(ctx):
    # Asegúrate de que esta carpeta exista
    img_name = random.choice(os.listdir('Bot Python Pro M1 Y M2/programacion'))
    with open(f'Bot Python Pro M1 Y M2/programacion/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def mem(ctx):
    # Asegúrate de que la carpeta 'images' exista
    img_name = random.choice(os.listdir('Bot Python Pro M1 Y M2/images'))
    with open(f'Bot Python Pro M1 Y M2/images/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

# --- COMANDOS DE JUEGOS Y UTILIDADES ---
@bot.command()
async def extra(ctx, category):
    category = category.lower()
    if category == "joke":
        await ctx.send("¿Por qué los carpinteros nunca se estresan? Porque siempre encuentran una solución a mano")
    elif category == "adivinanza":
        await ctx.send(
            "Soy pequeño pero poderoso,\nsi me olvidás todo se rompe,\nvoy al final de muchas líneas\ny en algunos lenguajes soy obligatorio.\nRespuesta: El punto y coma."
        )
    else:
        await ctx.send("Actividad no reconocida. Prueba con 'joke' o 'adivinanza'.")

@bot.command()
async def time(ctx):
    now = datetime.datetime.now()
    await ctx.send(f"La hora actual es: {now.strftime('%H:%M:%S')}")

@bot.command()
async def reciclar(ctx, *, objeto: str = ""):
    if objeto == "":
        await ctx.send("¡Hola! Decime qué querés reciclar. Ejemplo: `$reciclar papel` ♻️")
        return

    objeto = objeto.lower()

    # --- Lógica basada en Argentina.gob.ar ---
    
    # Vidrios
    if objeto in ["vidrio"]:
        await ctx.send("🟢 **Tacho Verde:** Solo Vidrios limpios.")

    # Papel y Cartón
    elif objeto in ["papel", "carton", "diario", "revista"]:
        await ctx.send("🔵 **Tacho Azul:** Todo lo que sea de papel o cartón, siempre que esté seco y sin grasa.")

    # Plásticos
    elif objeto in ["plastico"]:
        await ctx.send("🟡 **Tacho Amarillo:** Aquí van las botellas plásticas y envases de limpieza o higiene vacíos.")

    # Metales
    elif objeto in ["lata", "metal", "aluminio", "conserva"]:
        await ctx.send("🔘 **Tacho Gris:** Latas de bebidas, de conservas y otros objetos de metal limpios.")

    # Orgánicos
    elif objeto in ["yerba", "fruta", "verdura", "comida", "organico"]:
        await ctx.send("🟤 **Tacho Marrón:** Cáscaras, restos de comida y yerba. ¡Es ideal para hacer compost!")

    # Pilas y Baterías (Residuos Peligrosos)
    elif objeto in ["pila", "bateria", "pilas"]:
        await ctx.send("🔴 **Punto Especial:** ¡Cuidado! Las pilas y baterías contaminan mucho. No las tires al tacho; llevalas a un centro de recolección especial.")

    # Basura General
    else:
        await ctx.send("⚫ **Tacho Negro:** Si el objeto está muy sucio o no se puede reciclar, va a la basura común.") 

@bot.command()
async def video(ctx, *, busqueda: str):
    opciones = {"quiet": True, "default_search": "ytsearch1", "noplaylist": True}
    with yt_dlp.YoutubeDL(opciones) as ydl:
        info = ydl.extract_info(busqueda, download=False)
        if not info or "entries" not in info or len(info["entries"]) == 0:
            await ctx.send("❌ No encontré resultados.")
            return
        video_data = info["entries"][0]
        await ctx.send(f"🎬 **Encontré esto:**\n{video_data['webpage_url']}")

@bot.command()
async def ppt(ctx):
    await ctx.send("¿Piedra, papel o tijera? Escribe tu opción: 🪨 📄 ✂️")
    opciones = ['piedra', 'papel', 'tijera']
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel and m.content.lower() in opciones

    msg = await bot.wait_for('message', check=check)
    user_choice = msg.content.lower()
    bot_choice = random.choice(opciones)

    if user_choice == bot_choice:
        await ctx.send(f"Empate. Ambos elegimos **{bot_choice}**. 🤝")
    elif (user_choice == 'piedra' and bot_choice == 'tijera') or \
         (user_choice == 'papel' and bot_choice == 'piedra') or \
         (user_choice == 'tijera' and bot_choice == 'papel'):
        await ctx.send(f"¡Ganaste! Yo elegí **{bot_choice}**. 🏆")
    else:
        await ctx.send(f"Perdiste. Yo elegí **{bot_choice}**. 👻")

@bot.command()
async def guess(ctx):
    answer = random.randint(1, 20)
    intentos = 0
    await ctx.send('He pensado un número entre **1 y 20**. ¡Intenta adivinarlo! 🧐')
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel and m.content.isdigit()

    while True:
        msg = await bot.wait_for('message', check=check)
        intentos += 1
        guess_int = int(msg.content)
        if guess_int == answer:
            await ctx.send(f'¡Felicidades! 🎉 Era el **{answer}**. Lo lograste en **{intentos}** intentos.')
            break
        elif guess_int < answer:
            await ctx.send('Es **mayor**... ⬆️')
        else:
            await ctx.send('Es **menor**... ⬇️')

# --- COMANDO DE API EXTERNA ---
def get_dog_image_url():    
    url = 'https://dog.ceo/api/breeds/image/random'
    res = requests.get(url)
    return res.json()['message']

@bot.command()
async def dog(ctx):
    await ctx.send(f"¡Aquí tienes un perrito! 🐶\n{get_dog_image_url()}")

bot.run("MTQ3NDUzNzcxMjg1Njk4OTg1OA.Gt0NYb.30vmw4HE4LI2U7_Qho-g91K6ifQaxHbYI1G5Eo")