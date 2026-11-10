import discord
import os
import random
import aiohttp
import asyncio

from dotenv import load_dotenv
from discord.ext import tasks
from datetime import time
from zoneinfo import ZoneInfo

load_dotenv(override=True)
TOKEN = os.getenv("DISCORD_TOKEN")
CLANCHAT_ID = int(os.getenv("DISCORD_CLANCHAT_ID"))
QUOTES_CHANNEL_ID = int(os.getenv("DISCORD_QUOTES_CHANNEL_ID"))
LS_CHANNEL_ID = int(os.getenv("DISCORD_LS_CHANNEL_ID"))
FS25_PANEL_URL = os.getenv("FS25_PANEL_URL")

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot erfolgreich angemeldet {client.user}")

async def get_quotes():
    channel = client.get_channel(QUOTES_CHANNEL_ID)
    quotes = []

    async for message in channel.history(limit=1000):
        if message.content.strip() and not message.author.bot:
            quotes.append(message.content)

    if not quotes:
        print("Keine Zitate gefunden!")
        return None

    selected_quote = random.choice(quotes)
    return selected_quote


async def check_server_status():
    async with aiohttp.ClientSession() as session:
        async with session.get(FS25_PANEL_URL) as response:
            html = await response.text()

    if "status-indicator online" in html:
        return "🟢 Server ONLINE"
    elif "status-indicator offline" in html:
        return "🔴 Server OFFLINE"

async def start_server():
    async with aiohttp.ClientSession(
        cookie_jar=aiohttp.CookieJar(unsafe=True)
    ) as session:

        # Anmelden
        await session.post(FS25_PANEL_URL, data={
            "username": os.getenv("FS25_USERNAME"),
            "password": os.getenv("FS25_PASSWORD"),
            "login": "Login"
        })

        # Server starten
        async with session.post(
            FS25_PANEL_URL,
            params={"lang": "en"},
            data={
                "game_name": "HappyC",
                "admin_password": os.getenv("FS25_ADMIN_PASSWORD"),
                "game_password": os.getenv("FS25_GAME_PASSWORD", ""),
                "savegame": "1",
                "mp_language": "de",
                "auto_save_interval": "15",
                "stats_interval": "360",
                "pause_game_if_empty": "1",
                "start_server": "Start"
            },
            allow_redirects=False
        ) as response:
            html = await response.text()
            return response.status

async def stop_server():
    async with aiohttp.ClientSession(
        cookie_jar=aiohttp.CookieJar(unsafe=True)
    ) as session:

        await session.post(FS25_PANEL_URL, data={
            "username": os.getenv("FS25_USERNAME"),
            "password": os.getenv("FS25_PASSWORD"),
            "login": "Login"
        })

        async with session.post(
            FS25_PANEL_URL,
            data={"stop_server": "Stop"},
            allow_redirects=False
        ) as response:
            return response.status

async def restart_server():
    await stop_server()

    for _ in range(30):
        await asyncio.sleep(5)

        status = await check_server_status()
        if "offline" in status.lower():
            return await start_server()

    return "Timeout: Server wurde nicht neugestartet"

@tasks.loop(time=time(6, 3, tzinfo=ZoneInfo("Europe/Berlin")))
async def daily_status():
    status = await check_server_status()
    channel = client.get_channel(LS_CHANNEL_ID)
    if channel:
        await channel.send(f"Tägliche Serverprüfung: \n {status}")
        if "offline" in status.lower():
            await channel.send("Server wird nun gestartet...")
            await start_server()
            asyncio.sleep(50)
            await channel.send(await check_server_status())

@client.event
async def on_ready():
    if not daily_status.is_running():
        daily_status.start()

@client.event
async def on_message(message):
    if message.author.bot:
        return
    if message.channel.id == CLANCHAT_ID:
        text = message.content.lower()
        
        if "michel" in text and "zitat" in text:
            quote = await get_quotes()
            await message.channel.send(quote, mention_author=False)

        if "was hältst du" in text or "was haltet ihr" in text:
            await message.reply("Abstand!", mention_author=False)
 

    if message.channel.id == LS_CHANNEL_ID:
        original_text = message.content
        text = original_text.lower()
        
        if "offline" in text or "status" in text:
            status = await check_server_status()
            await message.reply(status, mention_author=False)
            if "offline" in status.lower():
                status = await start_server()
                await message.channel.send(f"Server wird gestartet...", mention_author=False)
                await asyncio.sleep(100)
                current_server_status = await check_server_status()
                await message.channel.send(current_server_status)
    
        if "RESTART" in original_text:
            await message.reply("🔄 Server wird neugestartet!", mention_author=False)
            await restart_server()
            await asyncio.sleep(100)
            status = await check_server_status()
            await message.channel.send(status, mention_author=False)

client.run(TOKEN)
