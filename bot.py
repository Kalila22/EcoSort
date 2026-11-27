
import os
import discord
import random
import requests
import uuid

from discord.ext import commands
from bot_logic import (
    get_fakta,
    get_tips,
    get_recycle,
    get_laut,
    predict_waste
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
MEME_FOLDER = os.path.join(BASE_DIR, "images(MODUL 2)")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)


@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')


@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')


@bot.command()
async def heh(ctx, count_heh=5):
    await ctx.send("he" * count_heh)


@bot.command()
async def choose(ctx, *choices: str):
    if choices:
        await ctx.send(random.choice(choices))
    else:
        await ctx.send("Berikan beberapa pilihan!")


@bot.command()
async def cool(ctx):
    await ctx.send('Yes, the bot is cool.')


@bot.command()
async def meme(ctx):
    images = os.listdir(MEME_FOLDER)
    img_name = random.choice(images)

    with open(os.path.join(MEME_FOLDER, img_name), "rb") as f:
        picture = discord.File(f)

    await ctx.send(file=picture)


def get_duck_image_url():
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command()
async def duck(ctx):
    image_url = get_duck_image_url()
    await ctx.send(image_url)


def get_fox_image():
    url = "https://randomfox.ca/floof/"
    res = requests.get(url)
    data = res.json()
    return data["image"]


@bot.command()
async def fox(ctx):
    await ctx.send(get_fox_image())


@bot.command()
async def fakta(ctx):
    await ctx.send(get_fakta())


@bot.command()
async def tips(ctx):
    await ctx.send(get_tips())


@bot.command()
async def recycle(ctx):
    await ctx.send(get_recycle())


@bot.command()
async def laut(ctx):
    await ctx.send(get_laut())


@bot.command()
async def upload(ctx):
    if not ctx.message.attachments:
        await ctx.send(
            "Silakan kirim foto sampah bersama perintah !upload!"
        )
        return

    for attachment in ctx.message.attachments:
        if (
            not attachment.content_type
            or not attachment.content_type.startswith("image/")
        ):
            await ctx.send("File yang kamu kirim bukan gambar!")
            continue

        filename = (
            str(uuid.uuid4()) + "_" +
            os.path.basename(attachment.filename)
        )

        filepath = os.path.join(UPLOAD_FOLDER, filename)

        try:
            await attachment.save(filepath)

            await ctx.send(
                "📸 Gambar berhasil diterima! "
                "EcoSort sedang menganalisis..."
            )

            result = predict_waste(filepath)

            await ctx.send(result)

        except Exception as e:
            print("Error:", e)
            await ctx.send(
                "Maaf, gambar gagal dianalisis. Coba lagi ya!"
            )


@bot.command()
async def perintah(ctx):
    await ctx.send(
        'Perintah bot: !hello !heh !choose !cool !meme '
        '!duck !fox !fakta !tips !recycle !laut !upload'
    )

bot.run("")
