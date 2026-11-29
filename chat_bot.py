import discord
import os
import random
import aiohttp
import asyncio
import time

from dotenv import load_dotenv
from discord.ext import tasks
from datetime import time as dt_time
from datetime import datetime
from zoneinfo import ZoneInfo

load_dotenv(override=True)
TOKEN = os.getenv("DISCORD_TOKEN")
CLANCHAT_ID = int(os.getenv("DISCORD_CLANCHAT_ID"))
QUOTES_CHANNEL_ID = int(os.getenv("DISCORD_QUOTES_CHANNEL_ID"))
LS_CHANNEL_ID = int(os.getenv("DISCORD_LS_CHANNEL_ID"))
FS25_PANEL_URL = os.getenv("FS25_PANEL_URL")
LS_CHAT_CHANNEL = 1553452486722060448

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)


# Chatbot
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

async def answer_goodMorning_message():
    answers = ["Morgääähn! :zany_face:" , 
                "servus grüezi und hallo" ,
                "Moin Moin!",
                "Moin :D ",
                "Moini :eyes:",
                "Mahl dir dei Zeit selbr!",
                "Servus!,"
                "Grüß Gott :D",
                "Gude",
                "Tach! :D",
                "Guada Morga! :D",
                "Morsche!",
                "Noch’n schwarzen Kaffee für mich, stark und schwarz, dunkelstarkschwarz!",
                "Guten Morgen! Und falls wir uns nicht mehr sehen: Guten Tag, guten Abend und gute Nacht!",
                "Good Morning, Vietnam!",
                "Wünscht ihr mir einen guten Morgen, oder meint ihr, dass es ein schöner Morgen ist, egal was ich wünsche?",
                "Okay, ihr Faulpelze, raus aus den Federn!",
                "Also heute ist der Murmeltiertag – schon wieder!",
                "Seid gegrüßt zu dieser frühen Stunde!",
                "Seid gegrüßt zu dieser frühen Stunde!",
                "Wohlan, welch prächtiger Morgen!",
                "Seid gegrüßt, edle Herrschaften!",
                "Habt Ihr wohl geruht, holde Maid?",
                "Einen gesegneten Morgen, werter Recke!",
                "Möge Euch dieser Tag Glück und Wohlstand bringen!",
                "Gott zum Gruße, edles Volk!",
                ]
    return random.choice(answers)

# LS BOT
game_clock = {"minutes": None, "started": None}
months = [
    "Januar", "Februar", "März", "April",
    "Mai", "Juni", "Juli", "August",
    "September", "Oktober", "November", "Dezember"
]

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

@tasks.loop(time=dt_time(6, 3, tzinfo=ZoneInfo("Europe/Berlin")))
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

# Bot Functions 
@client.event
async def on_message(message):
    message_count = 0
    last_date = None 
    if message.author.bot:
        return

    today = datetime.now(ZoneInfo("Europe/Berlin")).date()

    # Chat interactions
    if message.channel.id == CLANCHAT_ID:
        text = message.content.lower()
        
        if "michel" in text and "zitat" in text:
            quote = await get_quotes()
            await message.channel.reply(quote, mention_author=False)

        if "was hältst du" in text or "was haltet ihr" in text or "was halten wir davon" in text:
            await message.reply("Abstand!", mention_author=False)

        if "morgen" in text or "moin" in text:
            await message.reply("ich höre dich")
            if today != last_date:
                message_count = 0
                last_date = today
                await message.reply("case 1: last date:", last_date)

            if message_count < 4:
                message_count += 1
                await message.reply(await answer_goodMorning_message(), mention_author=False)
            
 
    # LS Server interactions in bot-channel
    if message.channel.id == LS_CHANNEL_ID:
        text = message.content.lower()
        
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

    if message.channel.id == LS_CHANNEL_ID or message.channel.id == LS_CHAT_CHANNEL:
        original_text = message.content
        text = original_text.lower()

        if original_text.startswith("SET DATE"):
            try:
                _, _, day, month, clock = original_text.split()
                hour, minute = map(int, clock.split(":"))
                day, month = int(day), int(month)

                if not (1 <= day <= 10 and 1 <= month <= 12
                        and 0 <= hour <= 23 and 0 <= minute <= 59):
                    raise ValueError

                game_clock["minutes"] = ((month - 1) * 10 + day - 1) * 1440 + hour * 60 + minute
                game_clock["started"] = time.time()

                await message.reply("✅ Ingame-Datum gespeichert!", mention_author=False)

            except ValueError:
                await message.reply("Format: SET DATE 10 12 14:30", mention_author=False)

        elif "monat" in text:
            print("DEBUG:", game_clock)

            if game_clock["started"] is None or game_clock["minutes"] is None:
                await message.reply("Bitte zuerst SET DATE verwenden.", mention_author=False)
                return

            elapsed = int((time.time() - game_clock["started"]) * 5 / 60)
            total = (game_clock["minutes"] + elapsed) % (120 * 1440)

            days, minutes = divmod(total, 1440)
            month, day = divmod(days, 10)
            hour, minute = divmod(minutes, 60)

            await message.reply(
                f"📅 {day + 1}. {months[month]}\n"
                f"🕒 {hour:02d}:{minute:02d} Uhr",
                mention_author=False
            )


client.run(TOKEN)
