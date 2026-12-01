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
FS25_PANEL_URL = os.getenv("FS25_PANEL_URL")
CLANCHAT_ID = int(os.getenv("DISCORD_CLANCHAT_ID"))
QUOTES_CHANNEL_ID = int(os.getenv("DISCORD_QUOTES_CHANNEL_ID"))
LS_CHANNEL_ID = int(os.getenv("DISCORD_LS_CHANNEL_ID"))
LS_CHAT_CHANNEL = 1553452486722060448

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)


# CHAT BOT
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

async def tankwiki(text):

    gameplay = {

    # Deutschland – Stufe 8
    'e 65 zwilling': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'e 75 ts': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Mobiler Heavy mit gutem Richtwinkel.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ferdinand': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Starkes Geschütz und gute Front.\n\n'
        'Weakspots: Untere Front und Wannenschultern.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'g.w. tiger p': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Hoher Alpha, große Silhouette.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'gst turm': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'hwk 12': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Gute Sichtweite und Mobilität.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'hwk 30': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Sehr gute Sichtweite und brauchbare HE.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'indien-pz.': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Guter Richtwinkel und präzises Geschütz.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'jagdtiger pr': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'jgtig.8,8 cm': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher DPM, langsame Plattform.\n\n'
        'Weakspots: Untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'jpanther 2': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Mobil, starke obere Front des Aufbaus.\n\n'
        'Weakspots: Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kanjpz': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Schnell, niedrige Silhouette und niedriger Alpha.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kanjpz 105': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Schneller TD mit 105-mm-Geschütz.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kanjpz 2': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kpz 07 rh': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Sehr hoher DPM, niedriger Alpha und gute Mobilität.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'lkpz 70 (k)': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'löwe': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Präzises Geschütz und starke Turmfront.\n\n'
        'Weakspots: Untere Front und Turmwangen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm 41 90 gf': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: 90-mm-Geschütz und starke HE, große Silhouette.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm 41 90 mm': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: 90-mm-Geschütz und starke HE, große Silhouette.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm48 rpz': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Starker Turm, Frontschild, großer Aufbau.\n\n'
        'Weakspots: Kuppel und Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'mauerbrecher': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Sehr langsam, dicke Panzerung.\n\n'
        'Weakspots: MG-Port, Kuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'mkpz 68 (p)': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'panther 8,8': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Präzises Geschütz, niedriger Alpha.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'panther 2': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Präziser Einzellader, große Silhouette.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'pz. 55': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'pz. 58': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Mobiler Einzellader, guter Richtwinkel.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'pz. 58 mutz': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Variante des Pz. 58, guter Richtwinkel.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'rhm.-b. wt': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Voll drehbarer Turm, gute Tarnung und Geschützwahl.\n\n'
        'Weakspots: Dünne Wanne und offener Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'schwarzpz.58': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Variante des Pz. 58, guter Richtwinkel.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'skorpion': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Mobiler Turm-TD mit hohem Alpha.\n\n'
        'Weakspots: Dünne Wanne und offener Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'skorpion g': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Variante des Skorpion, hoher Alpha.\n\n'
        'Weakspots: Dünne Wanne und offener Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tiger 2': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Präziser Einzellader, gute Front.\n\n'
        'Weakspots: Untere Front und Turmdach.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'vk 100.01 p': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Superschwer, hohe Struktur.\n\n'
        'Weakspots: Große Kuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'vk 168.01 p': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Superschwer, wie Mauerbrecher.\n\n'
        'Weakspots: MG-Port und Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'vk 45.02 a': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Mobiler Heavy, vergleichsweise schwache Front.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'vk 75.01 k': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Heckturm und hoher Alpha, Sidescraping.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'white dragon': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'windhund': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Belohnungs-Jagdpanzer; genaue Geschützkonfiguration vor Verwendung prüfen.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Deutschland – Stufe 9
    'e 50': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Schwere, schnelle Plattform, präzises Geschütz und Rammstöße.\n\n'
        'Weakspots: Untere Front und Turmfront.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'e 75': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Starke Wanne und hoher Alpha.\n\n'
        'Weakspots: Untere Front und Turmwangen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'e 77': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Kompakter Heavy, Hull-down nutzen.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'g.w. tiger': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Hoher Alpha, lange Nachladezeit.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'jagdtiger': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher DPM und starker Aufbau.\n\n'
        'Weakspots: Untere Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'jg.pz. e 90': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kpz 3 pr.07hk': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Belagerungsmodus für Präzision und DPM.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kpz 50 t': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Präziser Einzellader mit robuster Turmfront.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kpz ek i': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kunze panzer': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Wechsel zwischen Präzisions- und Mobilitätsmodus.\n\n'
        'Weakspots: Dünne Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'leopard pt a': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Präziser Einzellader und hoher Alpha.\n\n'
        'Weakspots: Dünne Wanne und Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'mäuschen': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Sehr schwer und langsam, Turm anwinkeln.\n\n'
        'Weakspots: Kuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ru 251': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Sehr mobil, gute Tarnung.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't 54d': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Robuster Turm und kompakte Silhouette.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't 55a': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Schnelle Schussfolge und niedrige Silhouette.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tiger-maus': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Heckturm und dicke Seiten.\n\n'
        'Weakspots: Untere Front und Turmwangen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tiii jäger': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'vk 45.02 b': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Heckturm, Sidescraping.\n\n'
        'Weakspots: Untere Front und Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'vpz 57': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wt auf pz. iv': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Präzise Geschütze und Heckturm.\n\n'
        'Weakspots: Offener, sehr dünner Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Deutschland – Stufe 10
    'automaton': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'e 100': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Wahl zwischen hohem Einzelschaden und schnellerem Geschütz.\n\n'
        'Weakspots: Turmwangen und untere Frontplatte.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'e 50 m': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Präziser Einzellader mit hoher Masse, gut zum Rammen.\n\n'
        'Weakspots: Untere Frontplatte und Turmfront.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'fossa vm 68': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'g.w. e 100': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Hoher Flächenschaden, große Silhouette.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'grille 15': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Präzises Geschütz mit hohem Alpha, begrenzter Turmdrehbereich.\n\n'
        'Weakspots: Dünner Aufbau und Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'jg.pz. e 100': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Extrem hoher Einzelschaden, lange Nachladezeit.\n\n'
        'Weakspots: Untere Frontplatte und Aufbau gegen hohe Durchschlagskraft.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kpz 67': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vielseitiger Heavy, Fahrzeugmechanik gesondert prüfen.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kpz. 07 p(e)': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Beweglicher Heavy mit guter Geschützhandhabung.\n\n'
        'Weakspots: Kommandantenkuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'leopard 1': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Präziser Einzellader, hoher Durchschlag und Mobilität.\n\n'
        'Weakspots: Fast gesamte Panzerung.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'maus': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Sehr hohe Strukturpunkte, Turm zwischen Schüssen anwinkeln.\n\n'
        'Weakspots: Turmwangen und untere Frontplatte.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'phönix': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'pz.kpfw. 7': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Heckturm, vorsichtig mit Wannenschultern.\n\n'
        'Weakspots: Turmdrehkranz und seitliche Ausbuchtung.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'rhm. pzw.': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Schneller Scout mit gutem Geschütz.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'schwertwal': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'vk 72.01 k': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Heckturm und hoher Einzelschaden.\n\n'
        'Weakspots: Seitliche Ausbuchtung am Turmring.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Deutschland – Stufe 11
    'borkenkäfer': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Laserzielmarkierung unterstützt das Team bei der Zielerfassung.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'hirschkäfer': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Stillstand oder langsame Fahrt lädt den Treibladungseffekt für mehr Schaden und Präzision auf.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'leopard 120': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Ballistikrechner verbessert die Genauigkeit bei langsamer Fahrt oder Stillstand.\n\n'
        'Weakspots: Dünne Wanne und Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'pz. neu': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Geschosskalibrierung: Schussparameter je nach Feuermodus anpassen.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'taschenratte': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Extrem schwerer Nahkampfpanzer mit zwei separat ladenden HE-Sekundärwaffen.\n\n'
        'Weakspots: Turmwangen und untere Frontplatte.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # UdSSR – Stufe 8
    'obj 703 ': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Doppelgeschütz, Einzelschüsse oder Salve.\n\n'
        'Weakspots: Untere Front und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'defender': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Keilfront und hoher Alpha.\n\n'
        'Weakspots: Untere Front und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'forest spirit': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Variante des SU-130PM, hoher Alpha.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'guard': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Heckturm, hoher Alpha, niedrige Silhouette.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'is-2-2': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Doppelgeschütz, flexible Schussfolge.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'is-3': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Keilfront und starker Turm.\n\n'
        'Weakspots: Untere Front und Turmdach.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'is-3a': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Dreier-Nachladeautomat mit umgekehrter Nachladelogik.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'is-5': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Keilfront, hoher Alpha und gute Mobilität.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'is-6': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Starke angewinkelte Seiten, geringer Standarddurchschlag.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'is-6 b': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Variante des IS-6, geringer Standarddurchschlag.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'is-m': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Heckturm, Sidescraping.\n\n'
        'Weakspots: Untere Front und Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'isu-122-2': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Doppelgeschütz, Salve oder Einzelbeschuss.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'isu-130': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Hoher Alpha mit besonderer Munitionswahl.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'isu-152': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Großkalibriges Geschütz, hoher Alpha.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'isu-152k': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Hoher Alpha und Durchschlag, lange Nachladezeit.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'k-2': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Sehr robuste Panzerung, schwächere Geschützhandhabung.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kirovets-1': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Mobiler Heavy mit Keilfront.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kust': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kv-4': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Schwere, kastenförmige Wanne, Sidescraping.\n\n'
        'Weakspots: Kuppel und flache Frontpartien.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kv-4 kresl.': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Heckturm und große Silhouette.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kv-4 ktts': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Heckturm-Aufbau und robuste Front.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kv-4 turch.': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kv-5': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hohe Struktur und dicke Seiten.\n\n'
        'Weakspots: Frontale Zusatztürme.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'lt-432': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Sehr flach, gute Tarnung und ungewöhnlich gute Panzerung.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'lts-85': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'lttb': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Hohe Mobilität und brauchbare Panzerung.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 168g': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 252u': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Keilfront und hoher Alpha.\n\n'
        'Weakspots: Untere Front und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 259a': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 274a': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Starker Alpha und robuste Turmfront.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 416': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Flacher Heckturm mit begrenztem Drehbereich, hohe Tarnung.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 701': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obsidian': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Niedriger Alpha und schnelle Schussfolge.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'peregrine': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Variante des IS-3A, Nachladeautomat.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'st-66': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'stg': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Heckturm, hoher Alpha, niedrige Silhouette.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'su-101': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Kompakter Sturm-TD mit begrenztem Richtbereich.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'su-130pm': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Teilweise drehbarer Turm, gute Tarnung und hoher Alpha.\n\n'
        'Weakspots: Dünne Wanne und offener Aufbau.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'su-14-2': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Hoher Alpha und geringe Mobilität.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't-103': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Drehbarer Turm und guter Durchschlag.\n\n'
        'Weakspots: Große Wanne und Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't-44': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Mobiler Einzellader mit niedrigem Profil.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't-44-100': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Mobiler Einzellader mit Seitenschürzen.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't-54 mod. 1': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Robuste Wanne und Turm, weniger mobil.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'titt': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'udarniy': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Starke Front und guter Alpha.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # UdSSR – Stufe 9
    '212a': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Hoher Alpha, geringe Mobilität.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'buryan': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'eclipse': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'is-3-2': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Doppelgeschütz, Einzelschüsse oder Salve.\n\n'
        'Weakspots: Untere Front und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'k-91-2': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'k-91-pt': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Mobiler turmloser TD.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kb-52': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 257': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: V-förmige Seitenwanne für Reverse Sidescraping.\n\n'
        'Weakspots: Untere Front und Turmdach.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 263': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Mobiler Sturm-TD mit offenem Aufbau.\n\n'
        'Weakspots: Untere Front und offener Aufbau.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 2652': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 265t': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 283': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Heckturm, Reverse Sidescraping prüfen.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 430': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Hoher Alpha und gute Wannenpanzerung.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 430 2': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Heckturm mit begrenztem Drehwinkel.\n\n'
        'Weakspots: Wanne und Turmdach.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 590': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Nachladeautomat, lange Nachladepausen einplanen.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 704': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Hoher Alpha mit BL-10.\n\n'
        'Weakspots: Untere Front und Aufbau.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 705': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Heckturm und hoher Alpha.\n\n'
        'Weakspots: Untere Front und Turmdach.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 752': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Dreischussmagazin, flache Silhouette.\n\n'
        'Weakspots: Untere Front und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 777': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Niedrige Silhouette, robuste Seiten.\n\n'
        'Weakspots: Untere Front und Turmfront.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'peerless': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'st-i': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Starker Turm und kräftige Front.\n\n'
        'Weakspots: Untere Front und Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'su-122v': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Belagerungsmodus und Magazin.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't-10': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Mobiler Heavy mit Keilfront.\n\n'
        'Weakspots: Untere Front und Wannenschultern.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't-54': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Rundturm und hohe Feuerrate.\n\n'
        'Weakspots: Untere Front und Turmdach.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't-54 ltwt.': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Mobiler Scout mit brauchbarer Panzerung.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # UdSSR – Stufe 10
    'is-4': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Starke Seitenpanzerung, klassisches Sidescraping.\n\n'
        'Weakspots: Untere Front und Kommandantenkuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'is-7': (
        'Ideal für aggressive Spieler an der Front und im Nahkampf. Nutze die Mobilität für frühe Schlüsselpositionen.\n'
        'Besonderheiten: Einzellader, starke Turmfront und gute Mobilität. Keilfront möglichst gerade zum Gegner ausrichten; Hull-down bevorzugen.\n\n'
        'Weakspots: Untere Front und angewinkelte Wannenschultern.\n'
        'Module: Munitionslager im vorderen Wannenbereich; Kraftstofftanks laut Spielerberichten seitlich im hinteren Wannendrittel. Exakte Grenzen nicht aktuell verifiziert.'
    ),
    'k-91': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Heckturm mit begrenztem Drehbereich, hohe Feuerrate und Tarnung.\n\n'
        'Weakspots: Wanne und Turmseiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 140': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Niedrige Silhouette, schneller Einzellader.\n\n'
        'Weakspots: Untere Front und Turmdach.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 260': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Mobiler Heavy mit Keilfront.\n\n'
        'Weakspots: Untere Front und angewinkelte Wannenschultern.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 261': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Flache Flugbahn, vergleichsweise präzise.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 268': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Hoher Alpha und gute Tarnung.\n\n'
        'Weakspots: Untere Front und seitlicher Aufbau.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 268/4': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Mobiler Sturm-TD mit starker Front.\n\n'
        'Weakspots: Untere Front und Kommandantenbereich.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 268/5': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Drehbarer Turm, hoher Alpha.\n\n'
        'Weakspots: Wanne und Turmfront.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 277': (
        'Für aggressive, erfahrene Spieler, die früh Schlüsselpositionen besetzen oder Mediums unterstützen. Vermeide langes Tanken über die Wanne.\n'
        'Besonderheiten: Einzellader, hohe Durchschlagskraft und starker Turm. Hull-down und Reverse Sidescraping bevorzugen.\n\n'
        'Weakspots: Untere Front und vordere Wannenschultern.\n'
        'Module: Munitionslager und Kraftstofftanks wurden bereits nach der Testphase umpositioniert (WG, Update 1.0.2). Spielerberichte nennen vordere Wanne und Turmheck als Munitionslager-Zonen; aktuelle exakte Positionen nicht bestätigt.'
    ),
    'obj 279 (e)': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vier Ketten, keine klassische untere Frontplatte.\n\n'
        'Weakspots: Obere Front bei Beschuss von oben und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 430u': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Starke Medium-Panzerung und hoher Alpha.\n\n'
        'Weakspots: Untere Front und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 452k': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Flacher Turm und hoher Einzelschaden.\n\n'
        'Weakspots: Untere Front und Wannenseiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 705a': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Heckturm und hoher Einzelschaden, Sidescraping.\n\n'
        'Weakspots: Untere Front und Turmdach.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 780': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Flache Silhouette und robuste Front.\n\n'
        'Weakspots: Untere Front und Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 907': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Runde Wanne mit abprallträchtigen Seiten.\n\n'
        'Weakspots: Untere Front und ungünstig getroffene Seiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'st-62 ver. 2': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'st-2': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Doppelgeschütz, Einzelschüsse oder Salve.\n\n'
        'Weakspots: Kommandantenkuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't-100 lt': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Sehr niedrige Silhouette und gute Tarnung.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't-13': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj t22': (
        'Für erfahrene, aggressive Medium-Spieler. Nutze Hull-down und ködere Schüsse über die geneigte Seitenpanzerung.\n'
        'Besonderheiten: Einzellader, gute Mobilität und starke Turmfront. V-förmige Seitenwanne begünstigt Reverse Sidescraping.\n\n'
        'Weakspots: Frontplatte und Kuppeln.\n'
        'Module: Motor im Wannenheck; Munitionslager und Kraftstofftanks nicht einzeln verifiziert.'
    ),
    't-62a': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Starker Turm, geringe Geschützneigung.\n\n'
        'Weakspots: Wanne und Turmdach.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'veles': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # UdSSR – Stufe 11
    'kr-1': (
        'Für aggressive, erfahrene Heavy-Spieler. Besetze früh Schlüsselpositionen und greife mit Unterstützung an.\n'
        'Besonderheiten: Rammkonfiguration, hohe Geschwindigkeit und starke Front.\n\n'
        'Weakspots: Untere Frontplatte; Keilfront nicht anwinkeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'obj 432u': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Thermische Überladung: längeres Warten vor dem Schuss erhöht den Schaden.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # USA – Stufe 8
    'aat60': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'alembic': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ambt': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Dreier-Nachladeautomat, gute Turmfront.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ares 75': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Maschinenkanone, Überhitzung vermeiden.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'astron rex': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Fünfer-Magazin mit langem Intraclip.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'bulldog': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Hohe Mobilität und gute Sichtweite.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'chrysler gf': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Heckturm, Sidescraping, geringer Standarddurchschlag.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'chrysler k': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Heckturm, Sidescraping, geringer Standarddurchschlag.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'chrysler mtc': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'imt': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'iron arnie': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Starke Turmfront und gute Durchschlagskraft.\n\n'
        'Weakspots: Kuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ironclad': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm-iii-y': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Ersatzkettenmechanik und Hügelspiel.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm-iv-y': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Ersatzkettenmechanik, guter Richtwinkel.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm40/m43': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Hoher Alpha, breiter Richtbereich.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm46 kr': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Klassischer Medium, guter Richtwinkel.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm47 improv.': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Robuste Turmpanzerung und guter Durchschlag.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm6a2e1': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Große Silhouette und starke Front, eingeschränktes Matchmaking.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'pershing': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vielseitiger Einzellader, guter Richtwinkel.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'renegade': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Sehr gute Geschützhandhabung.\n\n'
        'Weakspots: Große Kommandantenkuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't-832': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Robuster Turm und gute Präzision.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't25 pilot 1': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Guter Richtwinkel und Geschützhandhabung.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't26e4': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Zusatzpanzerung an Front und Turm, geringe Mobilität.\n\n'
        'Weakspots: Kuppel und freiliegende Turmbereiche.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't26e5': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Gute Turmpanzerung und hohe Feuerrate.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't26e5 p': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Variante des T26E5, Hull-down.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't28': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Starke Front, sehr langsam.\n\n'
        'Weakspots: Kuppeln und Seiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't28 prototype': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Teilweise drehbarer Turm, starke Front.\n\n'
        'Weakspots: Turmwangen und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't32': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Sehr starke Turmfront, gute Geschützneigung.\n\n'
        'Weakspots: Untere Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't34': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hoher Durchschlag und Alpha, lange Nachladezeit.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't34 b': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Variante des T34, hoher Durchschlag.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't42': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Guter Richtwinkel und Turm.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't69': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vierer-Magazin, geringer Standarddurchschlag.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't77': (
        'Für erfahrene Heavy-Unterstützungsspieler. Aus der Deckung Schaden austeilen und nach der Schussfolge zurückziehen.\n'
        'Besonderheiten: Dreier-Magazin mit langer Nachladepause.\n\n'
        'Weakspots: Wanne und Turmfront.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't92': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Gute Tarnung und hohe Feuerrate.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't95e2': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Klassischer Medium, große Kuppel.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tl-1 lpc': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Guter Richtwinkel und hoher Alpha.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ts-5': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher DPM, starke Front.\n\n'
        'Weakspots: Kuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ts-54': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Doppelgeschütz, Hull-down.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'xm57': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher Alpha, teilweise drehbarer Turm.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'xm66f': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Guter Richtwinkel und robuste Turmfront.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # USA – Stufe 9
    'ae phase i': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Starker Turm und guter Richtwinkel.\n\n'
        'Weakspots: Kuppel und untere Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ares 85': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Maschinenkanone, Hitze beachten.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ares mtb': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Maschinenkanone, kurze Feuerfenster.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'concept 1b': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Sehr mobil, starker Turm und guter Richtwinkel.\n\n'
        'Weakspots: Untere Wanne und Turmseiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'h3': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'jezevec': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ltc ii': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm-vi-y': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Ersatzkettenmechanik.\n\n'
        'Weakspots: Kuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm-vi-y (120)': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Ersatzkettenmechanik und 120-mm-Geschütz.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm-vii-y': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm103': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Gute Geschützhandhabung, Hull-down.\n\n'
        'Weakspots: Turmdach und Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm103m': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm46 patton': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Guter Richtwinkel und Geschützhandhabung.\n\n'
        'Weakspots: Wanne und Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm53/m55': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Gute Mobilität für eine Arty, großer Geschützrichtbereich.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'patton tank': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vielseitiger Einzellader, große Silhouette.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'peacekeeper': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'rambo': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'spht': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't30': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Turm-TD mit hohem Alpha, Hull-down.\n\n'
        'Weakspots: Wanne und Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't49': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Wahl zwischen konventionellem und großkalibrigem Geschütz.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't54 heavy': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hull-down mit hohem Alpha.\n\n'
        'Weakspots: Kuppel und untere Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't54e1': (
        'Für erfahrene Heavy-Unterstützungsspieler. Aus der Deckung Schaden austeilen und nach der Schussfolge zurückziehen.\n'
        'Besonderheiten: Vierer-Magazin und kurze Feuerstöße.\n\n'
        'Weakspots: Wanne und Turmfront.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't95': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Sehr langsam, extrem starke Front.\n\n'
        'Weakspots: Kuppeln und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tl-7': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Vierer-Magazin, aus Deckung feuern.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ts-6': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ts-60': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # USA – Stufe 10
    'aht-7': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ares 90': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Maschinenkanone, Hitze und Entfernung beachten.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm-v-y': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Ersatzkettenmechanik, Hull-down.\n\n'
        'Weakspots: Kuppel und untere Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm48 patton': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Gute Sichtweite, Geschützneigung und Handhabung.\n\n'
        'Weakspots: Kuppel und Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm60': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Mobiler Präzisions-Medium, gute Sichtweite.\n\n'
        'Weakspots: Große Kuppel und Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'mbt-b': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'sheridan': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Wahl zwischen konventionellem Geschütz und großkalibrigem Geschütz.\n\n'
        'Weakspots: Große, dünn gepanzerte Silhouette.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'stinger': (
        'Für erfahrene Heavy-Unterstützungsspieler. Aus der Deckung Schaden austeilen und nach der Schussfolge zurückziehen.\n'
        'Besonderheiten: Magazin, konzentrierter Schaden.\n\n'
        'Weakspots: Wanne und Turmfront.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't110e3': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Starke Front, kein Turm.\n\n'
        'Weakspots: Untere Front; Kuppel ist nicht generell ein schwacher Punkt.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't110e4': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher Alpha und begrenzter Turmdrehbereich.\n\n'
        'Weakspots: Kuppel, Turmfront und untere Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't110e5': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Präziser Einzellader, Hull-down und kurze Feuerfenster.\n\n'
        'Weakspots: Große Kommandantenkuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't57 heavy': (
        'Für erfahrene Heavy-Unterstützungsspieler. Aus der Deckung Schaden austeilen und nach der Schussfolge zurückziehen.\n'
        'Besonderheiten: Schnell feuerndes Magazin, lange Nachladepause.\n\n'
        'Weakspots: Wanne und Turmfront.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't92 hmc': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Großer Explosionsradius, lange Nachladezeit.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't95e6': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Hohe Feuerrate, guter Richtwinkel.\n\n'
        'Weakspots: Große Kuppel und Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # USA – Stufe 11
    'ares 90 c': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Maschinenkanone mit kontinuierlicher Schussfolge, auf Überhitzung achten.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'black rock': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Zwei Durchschläge schalten eine kurze Zweischussgarbe frei.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'gorilla': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Teilgeladenes Geschütz kann früher mit reduziertem Schaden und Durchschlag feuern.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'hacker': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Aktivierbarer Kreiselstabilisator für einen Schuss mit reduzierter Bewegungsstreuung.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't803': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Halbautomatisches Munitionslager: Durchschläge und Abschüsse verkürzen die Nachladezeit.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Frankreich – Stufe 8
    'a.p. amx 30': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Mobiler Einzellader.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'alby': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Turmlose Jagdpanzerplattform mit 400 Alpha laut Fahrzeugdaten; genaue Panzerungszonen prüfen.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'amx 50 100': (
        'Für erfahrene Heavy-Unterstützungsspieler. Aus der Deckung Schaden austeilen und nach der Schussfolge zurückziehen.\n'
        'Besonderheiten: Großes Magazin, lange Nachladepause.\n\n'
        'Weakspots: Wanne und Turmseiten nicht unnötig zeigen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'amx 65 t': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hull-down mit Vorsicht, große Silhouette.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'amx ac 48': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Magazingeschütz und turmloser Aufbau.\n\n'
        'Weakspots: Aufbauten und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'amx cda 105': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Hoher Durchschlag und gute Mobilität.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'amx cdc': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Sehr mobil, große dünne Silhouette.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'amx m4 49': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Starke Front, schwächere Seiten.\n\n'
        'Weakspots: Kuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'amx m4 49 l': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Variante des AMX M4 49, Frontpanzerung.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'b-c 12 t': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Vierer-Magazin und gute Tarnung.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'bourrasque': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Zweier-Magazin, sehr mobil und gute Tarnung.\n\n'
        'Weakspots: Dünne Wanne und Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'brennos': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ebr 75 fl 10': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Radfahrwerk und Zweier-Magazin.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'elc even 90': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Winzige Silhouette, Dreier-Magazin und hervorragende Tarnung.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'fcm 50 t': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Sehr mobiler Heavy mit niedrigem Alpha und Sondermatchmaking.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'lorr. 155 51': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Mobile Arty mit guter Beschleunigung.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'lorr. 40 t': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vierer-Magazin und hohe Mobilität.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'lynx 6x6': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Radfahrwerk mit zwei Fahrmodi.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm4a1 rev.': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Hoher Alpha, guter Richtwinkel, dünne Wanne.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'miel': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Variante des Bourrasque, Zweier-Magazin.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'sfac 105': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Doppelgeschütz, alternative Schussmodi.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'somua sm': (
        'Für erfahrene Heavy-Unterstützungsspieler. Aus der Deckung Schaden austeilen und nach der Schussfolge zurückziehen.\n'
        'Besonderheiten: Fünfer-Magazin und robuste Front.\n\n'
        'Weakspots: Wanne und Turmseiten nicht unnötig zeigen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Frankreich – Stufe 9
    'amx 13 90': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Vierer-Magazin, Scout und Flanker.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'amx 30': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Beweglicher Einzellader mit wenig Schutz.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'amx 50 120': (
        'Für erfahrene Heavy-Unterstützungsspieler. Aus der Deckung Schaden austeilen und nach der Schussfolge zurückziehen.\n'
        'Besonderheiten: Vierer-Magazin, lange Nachladepause.\n\n'
        'Weakspots: Dünne Turmseiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'amx m4 51': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Starke Front, hoher Richtwinkel.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenschultern.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'b-c 155 55': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Drehbarer Turm, bewegliche Arty.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'b-c 25 t ap': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Großes Magazin, mobile Flankenangriffe.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'char futur 4': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vierer-Magazin, langer Intraclip und Reload.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'char mle. 75': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Garbenfeuer und Fahrmodus, geringe Tarnung in schnellerem Modus.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'char murat': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ebr 90': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Radfahrwerk, hohe Geschwindigkeit.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'erac 105 pr': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'fantôme': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'foch': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Turmloser TD, Frontpanzerung und Feuerkraft.\n\n'
        'Weakspots: Entfernungsmesser und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'leox': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'lorraine 50 t': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Mobiler Heavy mit Einzellader; Frontpanzerung nicht überschätzen.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm47 chevalier': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'projet louis': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'sentinelle': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'terrifiant': (
        'Für erfahrene Heavy-Unterstützungsspieler. Aus der Deckung Schaden austeilen und nach der Schussfolge zurückziehen.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne und Turmseiten nicht unnötig zeigen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'vcs 6x6': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'vercingétorix': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Frankreich – Stufe 10
    'amx 13 105': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Dreischüssiger Autoloader, aktive und passive Aufklärung.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'amx 30 b': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Mobiler Einzellader, gute Feuerrate.\n\n'
        'Weakspots: Große Kuppel und dünne Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'amx 50 b': (
        'Für erfahrene Heavy-Unterstützungsspieler. Aus der Deckung Schaden austeilen und nach der Schussfolge zurückziehen.\n'
        'Besonderheiten: Mobiler Vierer-Autoloader, kaum zuverlässige Turmpanzerung.\n\n'
        'Weakspots: Turm und Wannenflanken.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'amx m4 54': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hoher Alpha mit großem Geschütz, Wanne frontal halten.\n\n'
        'Weakspots: Wannenschultern, Kuppeln und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'b-c 155 58': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Magazingeschütz und drehbarer Turm.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'b-c 25 t': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Fünfschüssiger Autoloader, Flanken und Aufräumen.\n\n'
        'Weakspots: Fast gesamte Panzerung.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'durendal': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ebr 105': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Radfahrwerk mit Fahrmodi und hoher Geschwindigkeit.\n\n'
        'Weakspots: Dünne Wanne, Räder sind keine zuverlässigen Schadenszonen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'foch 155': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Dreischüssiger Autoloader mit hohem Alpha.\n\n'
        'Weakspots: Entfernungsmesser und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'foch b': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Großes Magazin, kurze Schussfolge.\n\n'
        'Weakspots: Entfernungsmesser und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Frankreich – Stufe 11
    'as-xx 40 t': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Magazinnachladung kann zum Feuern unterbrochen und anschließend fortgesetzt werden.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'fauteur': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Induktionstreibstoff-Nachbrenner erhöht den Schaden bei aufgeladener Mechanik.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'imbattable': (
        'Für erfahrene Heavy-Unterstützungsspieler. Aus der Deckung Schaden austeilen und nach der Schussfolge zurückziehen.\n'
        'Besonderheiten: Kassettenmagazin beginnt bei einer Restgranate nachzuladen; letzter Schuss verlängert den Wechsel.\n\n'
        'Weakspots: Wanne und Turmseiten nicht unnötig zeigen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Großbritannien – Stufe 8
    'at 15': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hohe Feuerrate und starke Front.\n\n'
        'Weakspots: Große Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'caernarvon': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hohe Feuerrate, starker Turm.\n\n'
        'Weakspots: Untere Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'caernarvon ax': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hohe Feuerrate, guter Richtwinkel.\n\n'
        'Weakspots: Untere Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'caliban': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Zweier-Nachladeautomat, extrem hoher Alpha, unpräzise.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'centurion 5/1': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Starke obere Front und guter Turm.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'centurion i': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Guter Richtwinkel, hoher Durchschlag.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'charioteer': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Drehbarer Turm, hohe Mobilität und HESH.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'charlemagne': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hoher Alpha und guter Richtwinkel, geringe Granatengeschwindigkeit.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'chieftain/t95': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Guter Turm und Richtwinkel.\n\n'
        'Weakspots: Große Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'chimera': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Sehr hoher Alpha für einen Medium.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'conceiver': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Doppelgeschütz mit Feuermodi.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'contradictious': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Doppelgeschütz mit Feuermodi.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'crusher': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'fv207': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Steile Flugbahn und breite Feuerwinkel.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'fv4202': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Guter Richtwinkel und geneigte Turmfront.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'gonsalo': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hoher Alpha, HESH und unpräzises Geschütz.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'gsor 1008': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Vierer-Magazin, voll drehbarer Turm.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'gsor 1010': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Radfahrwerk, guter Alpha und Mobilität.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'jade coil': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'lhmtv': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Kleine Silhouette und gute Tarnung.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'nemesis': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'nergal': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'nomad': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Variante des Charioteer, HESH und Mobilität.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'saladin': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Radfahrwerk, gute Geschützhandhabung.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'senlac': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Guter Richtwinkel und starke HE.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'turtle i': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher DPM und guter Richtwinkel.\n\n'
        'Weakspots: Flache Frontpartien gegen hohe Penetration.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Großbritannien – Stufe 9
    'avr fs': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Gute Tarnung, passive Aufklärung.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'centurion 7/1': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Hügelspiel und hoher Durchschlag, HESH.\n\n'
        'Weakspots: Wanne und Turmfront.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'chieftain p.': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hull-down, lange Nachladezeit.\n\n'
        'Weakspots: Kuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'cobra': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vierer-Magazin mit starker HESH; vor dem Angriff Ziele mit dünner Panzerung wählen.\n\n'
        'Weakspots: Wanne und Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'collector': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'conqueror': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Starker Turm und präzises Geschütz.\n\n'
        'Weakspots: Untere Front und Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'contender': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Doppelgeschütz mit Feuermodi.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'conway': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Turm-TD, Geschützwahl zwischen DPM und Alpha.\n\n'
        'Weakspots: Großer dünner Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'fv3805': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Steile Flugbahn und hoher Flächenschaden.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'gsor 1006/7': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Radfahrwerk und präzises Geschütz.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'gsor tank': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'headshaker': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'pike': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tortoise': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Extrem hoher DPM, langsamer Sturm-TD.\n\n'
        'Weakspots: Große Kuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Großbritannien – Stufe 10
    'badger': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher DPM, starker Aufbau.\n\n'
        'Weakspots: Untere Front und flache Seiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'canopener': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Doppelgeschütz mit wählbarem Feuermodus.\n\n'
        'Weakspots: Untere Front und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'centurion ax': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Präziser Einzellader, Hügelspiel.\n\n'
        'Weakspots: Untere Front und Turm gegen hohe Durchschlagskraft.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'chieftain': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hull-down-orientierter Heavy.\n\n'
        'Weakspots: Untere Wanne und Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'concept 5': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Radfahrwerk, hohe Mobilität und präzises Geschütz.\n\n'
        'Weakspots: Dünne Wanne und Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'conqueror gc': (
        'Für Spieler, die indirekte Feuerunterstützung bevorzugen. Unterstütze verbündete Flanken und verlege nach Bedarf.\n'
        'Besonderheiten: Steile Flugbahn, kann hinter Hindernisse schießen.\n\n'
        'Weakspots: Im direkten Gefecht sehr verwundbar, besonders Wanne und Ketten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'fv215b': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Heckturm, hoher DPM, Sidescraping mit Vorsicht.\n\n'
        'Weakspots: Untere Front und Wannenseiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'fv215b 183': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Sehr hoher Alpha, HESH und lange Nachladezeit.\n\n'
        'Weakspots: Wanne und Turmseiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'fv4005': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Sehr hoher Alpha, HESH, riesiger ungeschützter Turm.\n\n'
        'Weakspots: Turm und Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'gryphon': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'manticore': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Sehr gute Tarnung, begrenzte Feuerkraft und Munition.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    's. conqueror': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Starker Turm, guter Richtwinkel und hohe Feuerrate.\n\n'
        'Weakspots: Untere Front und kleine Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't95/fv4201': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Starke Turmfront, gute Geschützneigung.\n\n'
        'Weakspots: Untere Wanne und Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'triumphant': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'twin guardians': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'vickers 3': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Mobiler Präzisions-Medium.\n\n'
        'Weakspots: Dünne Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Großbritannien – Stufe 11
    'breaker': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Direktantrieb steigert Leistung und Geschwindigkeit bei längerer Vorwärtsfahrt.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'contriver': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Flexibler Einzelfeuer- und Doppelschussmodus.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'executor': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Rad-Medium mit aktivierbarem Turbolader für kurze Mobilitätsschübe.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # China – Stufe 8
    '110': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Keilfront und robuster Turm.\n\n'
        'Weakspots: Untere Front und Wannenschultern.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    '112': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Gute Front, Sondermatchmaking und niedriger Standarddurchschlag.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    '122 tm': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Hoher Alpha und guter Durchschlag, lange Nachladezeit.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    '59-patton': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Gute Geschützneigung.\n\n'
        'Weakspots: Große Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'alpine tiger': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Variante des WZ-111, Sondermatchmaking.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'bull demon': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'bz-166': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Raketenbooster, hoher Alpha.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'bz-176': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Raketenbooster und hoher Alpha mit besonderer HE.\n\n'
        'Weakspots: Turmdach und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'bz-74-1': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'first warrior': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'm41d': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Gute Mobilität und hohe Feuerrate.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't-34-2': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Hoher Alpha, niedrige Silhouette.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    't-34-3': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Hoher Alpha, Sondermatchmaking.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'type 59': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Robuster Turm, Sondermatchmaking.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'type 59 g': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Variante des Type 59, Sondermatchmaking.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-111': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Mobiler Heavy mit Sondermatchmaking.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-111 6': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-111-1 ft': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher Alpha, starker Aufbau.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-113-2': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Gute Turmpanzerung und Mobilität.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-120-1 ft': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher DPM, gute Tarnung und Mobilität.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-132': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Niedrige Silhouette, gutes Geschütz.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # China – Stufe 9
    'bz-58-2': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hoher Alpha und robuste Turmfront.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'bz-68': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Raketenbooster und hoher Alpha.\n\n'
        'Weakspots: Kuppeln und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    "dragon's soul": (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'dzt-159': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Raketenbooster für schnelle Angriffe.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'pgz-70': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-111 1-4': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Mobiler Heavy mit hohem Alpha.\n\n'
        'Weakspots: Untere Front und Wannenschultern.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-111g ft': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher Alpha und gute Frontpanzerung.\n\n'
        'Weakspots: Untere Front und Seiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-114': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hoher Alpha und robuste Panzerung, lange Ziel- und Nachladezeit.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-120': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Hoher Alpha, geringe Geschützneigung.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-120g ft': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-132a': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Mobiler Scout mit brauchbarer Feuerkraft.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'yong bing': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ziqiang': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenseiten prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # China – Stufe 10
    '113': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Flacher Heavy, gute Seitenpanzerung.\n\n'
        'Weakspots: Untere Front und Wannendach.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    '113 bo': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Variante des 113, flache Silhouette.\n\n'
        'Weakspots: Untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    '114 sp2': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Drehbarer Turm, präzises Geschütz mit hohem Alpha.\n\n'
        'Weakspots: Dünne Wanne und Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    '116-f3': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Dreischüssiger Autoloader mit langer Nachladepause.\n\n'
        'Weakspots: Untere Front und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    '121': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Hoher Alpha, starker Turm, begrenzte Geschützneigung.\n\n'
        'Weakspots: Untere Front und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    '121b': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Schneller Einzellader mit guter Durchschlagskraft.\n\n'
        'Weakspots: Wanne und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'bz-72-1': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'bz-75': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Raketenbooster, hoher Alpha.\n\n'
        'Weakspots: Kuppeln und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'bzt-70': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'divine valor': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'erlang shen': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'fireborn': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'monkey king': (
        'Für aktive Medium-Spieler mit Erfahrung im Nahkampf. Unterstütze die Front, flankiere und nutze kurze Feuerfenster.\n'
        'Besonderheiten: Variante des 121B.\n\n'
        'Weakspots: Wanne und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-111 5a': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Mobiler Heavy mit hohem DPM.\n\n'
        'Weakspots: Untere Front und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-111 ql': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Variante des 5A.\n\n'
        'Weakspots: Untere Front und Kuppeln.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-113g ft': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher Alpha und starker Aufbau.\n\n'
        'Weakspots: Untere Front und Seiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-132-1': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Scout mit brauchbarer Turmpanzerung und starkem Geschütz.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'yongshi': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # China – Stufe 11
    'bz-79': (
        'Für aggressive, erfahrene Heavy-Spieler. Besetze früh Schlüsselpositionen und greife mit Unterstützung an.\n'
        'Besonderheiten: Flüssigtreibstoffbooster mit Überhitzung; rechtzeitig abkühlen lassen.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenschultern prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ptz-78': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Feststoffbooster verbessern Beschleunigung und Wendigkeit.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wz-219': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Infrarot-Ortung verbessert das Aufspüren von Gegnern; aktives Scannen kann dich selbst aufdecken.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Japan – Stufe 8
    'chi-se': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Geschützkühlung erhöht Präzision.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'edelweiss': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Gute Mobilität, konventioneller Einzellader.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ho-ri 2': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher Durchschlag und Alpha.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ka-ri': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Guter Durchschlag und hoher Alpha, turmlos.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'nameless': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Robuste Front, geringe Geschützneigung.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'o-ho': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Superschwerer Heavy, hohe Struktur.\n\n'
        'Weakspots: Flache Frontpartien.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'sta-1': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Guter Richtwinkel und Feuerrate.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'sta-2': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Mobiler Einzellader, guter Richtwinkel.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'stitch': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'type 57': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Geschützkühlung erhöht Präzision.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'type 63': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Geschützkühlung und hydropneumatisches Fahrwerk.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Japan – Stufe 9
    'ho-ri 1': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher Durchschlag und Alpha, turmlos.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kame': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'saryuda': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'type 4 h': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Superschwerer Heavy mit hohem Alpha.\n\n'
        'Weakspots: Flache Frontpartien gegen hohe Penetration.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'type 61': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Guter Richtwinkel, hohe Feuerrate.\n\n'
        'Weakspots: Große Kuppel und dünne Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'type 68': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Geschützkühlung für Präzision und guter Richtwinkel.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Japan – Stufe 10
    'ashigaru': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ho-ri 3': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Hoher Durchschlag und Alpha, turmlos.\n\n'
        'Weakspots: Untere Front und flache Aufbaubereiche.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'stb-1': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Hydropneumatisches Fahrwerk und hoher DPM.\n\n'
        'Weakspots: Untere Wanne und Turmfront gegen hohe Durchschlagskraft.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'type 5 h': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Sehr schwere Plattform mit hoher Struktur.\n\n'
        'Weakspots: Flache Frontpartien und Kuppel gegen hohe Durchschlagskraft.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'type 71': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Geschützkühlung für Präzision, hydropneumatisches Fahrwerk.\n\n'
        'Weakspots: Untere Wanne und Kuppel.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Japan – Stufe 11
    'shugo': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Separat ladender Raketenwerfer neben dem Hauptgeschütz.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'stk-2': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Aktive Geschützkühlung erhöht die Präzision beim Feuern eines kalten Geschützes.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Tschechoslowakei – Stufe 8
    'blesk': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Maschinenkanone, kurze Feuerfenster.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'projekt ion': (
        'Für erfahrene Heavy-Unterstützungsspieler. Aus der Deckung Schaden austeilen und nach der Schussfolge zurückziehen.\n'
        'Besonderheiten: Zweier-Magazin, hoher Alpha.\n\n'
        'Weakspots: Wanne und Turmseiten nicht unnötig zeigen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'shptk-tvp': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Sehr hohe Feuerrate und starke HE, niedriger Alpha.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'squall': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Maschinenkanone, begrenzte effektive Reichweite.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'szdv vz. 50': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tnh 105/1000': (
        'Für erfahrene Heavy-Unterstützungsspieler. Aus der Deckung Schaden austeilen und nach der Schussfolge zurückziehen.\n'
        'Besonderheiten: Wahl zwischen Einzellader und Zweier-Magazin.\n\n'
        'Weakspots: Wanne und Turmseiten nicht unnötig zeigen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tvp vtu': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Klassischer Einzellader, wenig Panzerung.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'škoda t 27': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Dreier-Magazin, mobil.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'škoda t 56': (
        'Für erfahrene Heavy-Unterstützungsspieler. Aus der Deckung Schaden austeilen und nach der Schussfolge zurückziehen.\n'
        'Besonderheiten: Zweier-Magazin mit hohem Alpha.\n\n'
        'Weakspots: Kuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'šotek': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Jagdpanzer-Variante des ShPTK-TVP; schnelle Schussfolge und HESH/HE nur bei passender Panzerung einsetzen.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Tschechoslowakei – Stufe 9
    'jasan': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'medvěd': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ogar': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tbt': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tnh t vz. 51': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Wahl zwischen Einzellader und Zweischussmagazin.\n\n'
        'Weakspots: Kuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tt-130m': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Raketenbooster für kurze Beschleunigung.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'vlkodav': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'šelma': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Maschinenkanone, auf kurze Reichweite und Feuerfenster achten.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'škoda t 50': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Dreier-Magazin mit kurzem Intraclip.\n\n'
        'Weakspots: Dünne Wanne und Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Tschechoslowakei – Stufe 10
    'dbv-152': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Hoher Alpha und beweglicher Turm.\n\n'
        'Weakspots: Dünner Aufbau und Wanne.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'dravec': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tesák': (
        'Für erfahrene Aufklärungsspieler. Nutze Tarnung, Sichtweite und Mobilität; Schaden erst bei sicheren Gelegenheiten.\n'
        'Besonderheiten: Maschinenkanone, auf kurze Reichweite und Feuerfenster achten.\n\n'
        'Weakspots: Ketten und frei sichtbare Wannenflächen; keine zuverlässige Panzerung voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tvp t 50/51': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vierer-Magazin mit kurzem Intraclip.\n\n'
        'Weakspots: Dünne Wanne und Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'vz. 55': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Wahl zwischen Einzellader und Zweischussmagazin.\n\n'
        'Weakspots: Kuppel und untere Front.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Tschechoslowakei – Stufe 11
    'vz. 63p': (
        'Für aggressive, erfahrene Heavy-Spieler. Besetze früh Schlüsselpositionen und greife mit Unterstützung an.\n'
        'Besonderheiten: Adaptive Zündereinstellung: Durchschlag verbessert den Folgeschaden, Abpraller den Folgedurchschlag.\n\n'
        'Weakspots: Untere Front, Kuppeln und Wannenschultern prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Polen – Stufe 8
    '50tp pr.': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hoher Alpha und starker Turm.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    '50tp r.': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Variante des 50TP prototyp.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    '53tp': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hoher Alpha und brauchbarer Turm.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    '56tp': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Guter Richtwinkel und Mobilität.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'cs-52 c': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'cs-52 lis': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Hoher Alpha und schnelle Premiumgranaten.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'cs-53': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Klassischer Einzellader und gute Mobilität.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'dream chaser': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'grom': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Distanzabhängiger Schaden, hoher Alpha auf kurze Distanz.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'husarz': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'kilana': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Distanzabhängiger Schaden, möglichst kurze Schussdistanz.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'krazownik': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'wojtek': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Polen – Stufe 9
    '50tp': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Hoher Alpha und gute Turmpanzerung.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    '63tp': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'cs-59': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Schneller Einzellader, Unterstützung aus zweiter Reihe.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'gonkiewicza': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Distanzabhängiger Schaden, nah am Ziel spielen.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'pancernik': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Polen – Stufe 10
    '60tp': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Sehr hoher Alpha und starker Turm.\n\n'
        'Weakspots: Untere Front, Kuppel und Turmdrehkranz.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'ashbringer': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'bzyg': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'błyskawica': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Distanzabhängiger Schaden, möglichst kurze Schussdistanz.\n\n'
        'Weakspots: Untere Front und Seiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'cs-63': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Turbo-Modus für frühe Positionen, im Normalmodus schießen.\n\n'
        'Weakspots: Wanne und Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'hurricane': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Variante des CS-63, Turbo-Modus.\n\n'
        'Weakspots: Wanne und Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Polen – Stufe 11
    'szakal': (
        'Für mobile Unterstützungsspieler. Nutze Distanz, Deckung und schnelle Positionswechsel.\n'
        'Besonderheiten: Taktischer Triebwerksblock verbessert je nach Fahrmodus Mobilität oder Geschützleistung.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; Panzerung nicht blind voraussetzen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Schweden – Stufe 8
    'emil 1951': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Dreier-Magazin und hohe Mobilität.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'emil i': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Dreier-Magazin, starke Turmfront und guter Richtwinkel.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'lansen c': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Hoher Alpha, guter Richtwinkel und Mobilität.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'p:victoria': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Variante des Strv 81, guter Richtwinkel.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'stridsyxa': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'strv 81': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Centurion-ähnlicher Medium, guter Richtwinkel.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'strv s1': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Belagerungsmodus, hohe Tarnung und Durchschlag.\n\n'
        'Weakspots: Overmatch und Seiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'tornvagn': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Starker Turm und guter Richtwinkel, langsame Schussfolge.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'udes 03': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Belagerungsmodus, niedrige Silhouette und hohe Tarnung.\n\n'
        'Weakspots: Overmatch und Seiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'udes 14 5': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Hydropneumatisches Fahrwerk und hoher Alpha.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Schweden – Stufe 9
    'ambassador': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'emil 2': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Dreier-Magazin, starke Turmfront und großer Richtwinkel.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'lätt strf 120': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'strv 103-0': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Belagerungsmodus, gute Tarnung.\n\n'
        'Weakspots: Dünne Panzerung gegen Overmatch.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'strv k': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Konventioneller Einzellader und guter Richtwinkel.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'udes 03 3': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Dreischussmagazin und hydropneumatisches Fahrwerk.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'udes 16': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Hydropneumatisches Fahrwerk, flacher Turm.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Schweden – Stufe 10
    'kranvagn': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Dreischussmagazin und starke Turmfront, großer negativer Richtwinkel.\n\n'
        'Weakspots: Wanne und Turmseiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'strv 103b': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Belagerungsmodus, sehr gute Tarnung und starke Neigung.\n\n'
        'Weakspots: Dünne Platten gegen Overmatch, Seiten und Heck.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'udes 15/16': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Hydropneumatisches Fahrwerk und flacher Turm.\n\n'
        'Weakspots: Wanne, Turmdach und Seiten.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Schweden – Stufe 11
    'bv-111': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Externe Munitionszufuhr für höheren Alpha bei geringerer Mobilität und Feuerrate.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'strv 107-12': (
        'Für geduldige Jagdpanzer-Spieler. Nutze Büsche und Schusslinien; wechsle bei Aufklärung die Position.\n'
        'Besonderheiten: Bunkermodus erhöht Präzision und Feuerrate, schränkt die Bewegung stark ein.\n\n'
        'Weakspots: Wanne, Aufbau und Flanken schützen; genaue Panzerung prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Italien – Stufe 8
    'bisonte c45': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Dreier-Nachladeautomat, starker Turm.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'mars': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Variante des Progetto 46, Dreier-Nachladeautomat.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'p.44 pantera': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Dreier-Nachladeautomat und hohe Mobilität.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'progetto 46': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Dreier-Nachladeautomat, sehr flexibel.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'progetto 54': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Dreier-Nachladeautomat, guter Richtwinkel.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'prototipo 6': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'smv cc-67': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Magazin mit langen Schussabständen, starke Front.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'stone sentinel': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'vipera': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Fünfer-Magazin mit langen Schussabständen, starke Front.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Italien – Stufe 9
    'cc-1 mk. 2': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Magazin mit langen Schussabständen, starke Front.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten prüfen; Flanken vermeiden.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'felice': (
        'Für flexible Medium-Spieler. Wechsle die Flanke und nutze Gelände sowie gegnerische Nachladezeiten.\n'
        'Besonderheiten: Einzellader mit hohem Alpha; nicht wie einen Nachladeautomaten spielen.\n\n'
        'Weakspots: Wanne, Turmseiten und Kuppeln im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'predatore': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'progetto 66': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Dreier-Nachladeautomat, guter Richtwinkel.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'serpente': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'standard b': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Dreier-Nachladeautomat und hohe Mobilität.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'toro': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Nachladeautomat, schwere Unterstützungsrolle.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Italien – Stufe 10
    'carro 45 t': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vierer-Nachladeautomat, gute Feuerstöße.\n\n'
        'Weakspots: Wanne und Turmfront.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'coccodrillo': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Vorläufig: individuelle Ladeart und besondere Mechaniken noch nicht verifiziert.\n\n'
        'Weakspots: Untere Front, Kuppeln und Seiten im Panzerungsmodell prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'lion': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vierer-Nachladeautomat mit ungewöhnlicher Nachladereihenfolge.\n\n'
        'Weakspots: Wanne und Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'minotauro': (
        'Für Spieler, die mit Jagdpanzern die Front unterstützen. Wähle geschützte Schusspositionen und halte Gegner vor dem Geschütz.\n'
        'Besonderheiten: Fünfschussmagazin mit langem Intraclip und starker Front.\n\n'
        'Weakspots: Untere Front und Seiten, begrenzter Turmdrehbereich.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'progetto 65': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vierer-Nachladeautomat, flexibel zwischen Einzel- und Magazinfeuer.\n\n'
        'Weakspots: Wanne und Turm.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
    'rinoceronte': (
        'Für Spieler, die im Heavy-Korridor um Positionen kämpfen. Nutze Deckung, kurze Feuerfenster und gegebenenfalls Hull-down oder Sidescraping.\n'
        'Besonderheiten: Dreischüssiger Nachladeautomat, lange Nachladezeiten.\n\n'
        'Weakspots: Untere Front und Turmschwachstellen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),

    # Italien – Stufe 11
    'cav 71': (
        'Für erfahrene Medium-Spieler, die Feuerfenster gut einschätzen. Flankiere, schieße aus Deckung und ziehe dich bei Gegenfeuer zurück.\n'
        'Besonderheiten: Vierer-Nachladeautomat mit Ladungen zur beschleunigten Nachladung einzelner Granaten.\n\n'
        'Weakspots: Wanne und Turmseiten schützen; genaue Frontschwachstellen prüfen.\n'
        'Module: Interne Positionen nicht einzeln verifiziert.'
    ),
}

    text = text.replace(" ", "")
    
    for key in gameplay:
        if key.replace(" ", "") in text:
            return (f"Informationen zu {key}:\n" + f"{gameplay[key]}\n" + "Zusammengefasst von GPT 6.2")

    return "Fahrzeug nicht gefunden"
    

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



# BOT FUNCTIONS
@client.event
async def on_message(message):
    message_count = 0
    last_date = None 
    if message.author.bot:
        return

    today = datetime.now(ZoneInfo("Europe/Berlin")).date()

    # CLANCHAT INTERACTIONS
    if message.channel.id == CLANCHAT_ID:
        text = message.content.lower()
        
        if "michel" in text and "zitat" in text:
            quote = await get_quotes()
            await message.reply(quote, mention_author=False)

        if "was hältst du" in text or "was haltet ihr" in text or "was halten wir davon" in text:
            await message.reply("Abstand!", mention_author=False)

        if "guten morgen" in text or "moin" in text:
            await message.reply(await answer_goodMorning_message(), mention_author=False)

        if "michel" in text and "spielweise" in text:
            await message.reply(await tankwiki(text))



            
 
    # LS SERVER INTERACTIONS
    if message.channel.id == LS_CHANNEL_ID:
        original_text = message.content
        text = original_text.lower()
        
        if "offline" in text or "status" in text:
            status = await check_server_status()
            await message.reply(status, mention_author=False)
            if "offline" in status.lower():
                status = await start_server()
                await message.channel.send("Server wird gestartet...")
                await asyncio.sleep(100)
                await message.channel.send(await check_server_status())
    
        if "RESTART" in original_text:
            await message.reply("🔄 Server wird neugestartet!", mention_author=False)
            await restart_server()
            await asyncio.sleep(100)
            status = await check_server_status()
            await message.channel.send(status, mention_author=False)

    if message.channel.id == LS_CHANNEL_ID:
        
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
