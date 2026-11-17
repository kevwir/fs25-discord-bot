import discord
import os
from dotenv import load_dotenv

load_dotenv(override=True)

TOKEN = os.getenv("DISCORD_TOKEN")
print(f"Token vorhanden: {bool(TOKEN)}")
print(f"Token-Länge: {len(TOKEN) if TOKEN else 0}")
CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID"))

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot erfolgreich angemeldet {client.user}")

client.run(TOKEN)
