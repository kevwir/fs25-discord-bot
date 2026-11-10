"""FS25 Discord-Bot – eigenständiger, experimenteller Prototyp.

Installieren (Python >= 3.10):
    python -m pip install -U discord.py aiohttp python-dotenv

Konfiguration in einer lokalen .env-Datei (niemals committen):
    DISCORD_TOKEN=DEIN_NEUER_DISCORD_BOT_TOKEN
    FS25_PANEL_URL=http://DEIN-SERVER:8190/index.html
    FS25_STATS_URL=https://DEIN-PANEL/feed/dedicated-server-stats.xml?code=DEIN_CODE
    DISCORD_GUILD_ID=123456789012345678
    FS25_ALLOWED_ROLE_ID=123456789012345678
    FS25_START_SERVICE=fs25.service

Optional (nur bei ausschließlich eigener administrativer Nutzung):
    FS25_PANEL_COOKIE=DEIN_SESSION_COOKIE

Hinweise:
- Der Statistik-Feed muss im FS25-Panel unter Settings > Miscellaneous aktiviert werden.
- Der Bot gibt bei Verbindungsproblemen 'Unbekannt' statt fälschlich 'Offline' aus.
- Eine Serverstart-Aktion ist nur mit einem vom Betreiber eingerichteten systemd-Dienst
  (und passender Betriebssystem-Berechtigung) möglich. Keine Webinterface-Endpunkte geraten.
- Die Ingame-Zeit wird derzeit nur als manuell erfasster Referenzwert verwaltet;
  eine verifizierte FS25-Schreibschnittstelle ist noch nicht integriert.
- Der Zeitkorrektur-Vorschlag basiert auf beobachteter Offline-Dauer und angenommener
  Zeitgeschwindigkeit; er wird NICHT automatisch ins Spiel geschrieben.
"""

from __future__ import annotations

import asyncio
import logging
import os
import re
import sqlite3
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse
import xml.etree.ElementTree as ET

import aiohttp
import discord
from discord import app_commands
from discord.ext import commands, tasks
from dotenv import load_dotenv

load_dotenv()
LOG = logging.getLogger("fs25-prototype")
DB_PATH = Path(os.getenv("FS25_DB_PATH", "fs25_prototype.sqlite3"))
PANEL_URL = os.getenv("FS25_PANEL_URL", "").strip()
STATS_URL = os.getenv("FS25_STATS_URL", "").strip()
PANEL_COOKIE = os.getenv("FS25_PANEL_COOKIE", "").strip()
START_SERVICE = os.getenv("FS25_START_SERVICE", "").strip()
GUILD_ID = int(os.getenv("DISCORD_GUILD_ID", "0") or "0")
ALLOWED_ROLE_ID = int(os.getenv("FS25_ALLOWED_ROLE_ID", "0") or "0")
POLL_SECONDS = max(15, int(os.getenv("FS25_POLL_SECONDS", "60")))
TIME_SCALE = max(0.0, float(os.getenv("FS25_TIME_SCALE", "1")))


def init_db() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS state (key TEXT PRIMARY KEY, value TEXT NOT NULL)")


def store(key: str, value: str) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("INSERT INTO state(key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (key, value))


def load(key: str) -> Optional[str]:
    with sqlite3.connect(DB_PATH) as conn:
        row = conn.execute("SELECT value FROM state WHERE key=?", (key,)).fetchone()
        return row[0] if row else None


@dataclass
class Snapshot:
    online: Optional[bool] = None
    players: tuple[str, ...] = ()
    players_count: Optional[int] = None
    max_players: Optional[int] = None
    game_time: Optional[str] = None
    game_day: Optional[str] = None
    source: str = "keine"
    error: Optional[str] = None


def parse_panel_status(html: str) -> Optional[bool]:
    """Nur den expliziten Status-Indikator werten, nie Login-Seiten als offline."""
    m = re.search(r'<div\b[^>]*class\s*=\s*["\']([^"\']*\bstatus-indicator\b[^"\']*)["\'][^>]*>', html, flags=re.I)
    if not m:
        return None
    classes = set(m.group(1).lower().split())
    if "online" in classes:
        return True
    if "offline" in classes:
        return False
    return None


def _local_tag(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()



def parse_stats(xml: str) -> Snapshot:
    """Liest Spielerinformationen und Spieldaten aus dem FS25-XML-Feed."""

    root = ET.fromstring(xml)
    snapshot = Snapshot(source="XML-Feed")

    for node in root.iter():
        tag = _local_tag(node.tag)
        text = (node.text or "").strip()
        attrs = {k.lower(): v for k, v in node.attrib.items()}

        # Allgemeine Serverinformationen
        if tag in ("server", "game"):
            for name in ("maxplayers", "max_players", "capacity"):
                if snapshot.max_players is None and attrs.get(name, "").isdigit():
                    snapshot.max_players = int(attrs[name])

            for name in ("players", "numplayers", "currentplayers"):
                if snapshot.players_count is None and attrs.get(name, "").isdigit():
                    snapshot.players_count = int(attrs[name])

        # Spielerinformationen
        if tag == "players":
            for name in ("online", "count", "numplayers", "players", "num"):
                if snapshot.players_count is None and attrs.get(name, "").isdigit():
                    snapshot.players_count = int(attrs[name])

            for name in ("max", "maxplayers", "capacity"):
                if snapshot.max_players is None and attrs.get(name, "").isdigit():
                    snapshot.max_players = int(attrs[name])

        # FS25-Spielerplätze
        if tag == "slots":
            if attrs.get("capacity", "").isdigit():
                snapshot.max_players = int(attrs["capacity"])

            if attrs.get("numused", "").isdigit():
                snapshot.players_count = int(attrs["numused"])

        # Einzelne Spieler
        if tag == "player":
            is_used = attrs.get("isused", "false").lower()
            name = attrs.get("name") or text

            if is_used == "true" and name:
                snapshot.players += (name,)

        # Ingame-Uhrzeit
        if tag in ("time", "gametime", "timeofday"):
            if text and snapshot.game_time is None:
                snapshot.game_time = text[:64]

        # Ingame-Tag
        if tag in ("day", "gameday", "daytime"):
            if text and snapshot.game_day is None:
                snapshot.game_day = text[:64]

    # Fallback: Spieler anhand ihrer Namen zählen
    if snapshot.players_count is None and snapshot.players:
        snapshot.players_count = len(snapshot.players)

    return snapshot



class FS25Client:
    def __init__(self, session: aiohttp.ClientSession):
        self.session = session

    async def fetch(self) -> Snapshot:
        snap = Snapshot()
        if PANEL_URL:
            try:
                headers = {"Cookie": PANEL_COOKIE} if PANEL_COOKIE else {}
                async with self.session.get(PANEL_URL, headers=headers, timeout=aiohttp.ClientTimeout(total=12)) as res:
                    res.raise_for_status()
                    html = await res.text()
                    snap.online = parse_panel_status(html)
                    snap.source = "Webpanel"
                    if snap.online is None:
                        snap.error = "Statusanzeige fehlt – Anmeldung oder HTML-Struktur prüfen."
            except (aiohttp.ClientError, asyncio.TimeoutError) as exc:
                snap.error = f"Panel nicht erreichbar: {type(exc).__name__}"
        if STATS_URL:
            try:
                async with self.session.get(STATS_URL, timeout=aiohttp.ClientTimeout(total=12)) as res:
                    res.raise_for_status()
                    parsed = parse_stats(await res.text())
                    snap.players = parsed.players
                    snap.players_count = parsed.players_count
                    snap.max_players = parsed.max_players
                    snap.game_time = parsed.game_time
                    snap.game_day = parsed.game_day
                    if snap.source == "keine":
                        snap.source = parsed.source
                    if not PANEL_URL:
                        # Ein erreichbarer Feed belegt nicht zuverlässig den LIVE-Status.
                        snap.error = "Status unbekannt: Für ONLINE/OFFLINE Panel-URL konfigurieren."
            except (aiohttp.ClientError, asyncio.TimeoutError, ET.ParseError) as exc:
                msg = f"XML-Feed nicht lesbar: {type(exc).__name__}"
                snap.error = f"{snap.error}; {msg}" if snap.error else msg
        if not PANEL_URL and not STATS_URL:
            snap.error = "FS25_PANEL_URL und FS25_STATS_URL nicht konfiguriert."
        return snap


init_db()
intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)
http: Optional[aiohttp.ClientSession] = None
client: Optional[FS25Client] = None
start_lock = asyncio.Lock()
latest = Snapshot()


def is_admin(member: discord.abc.User) -> bool:
    if not isinstance(member, discord.Member):
        return False
    if member.guild_permissions.administrator:
        return True
    return bool(ALLOWED_ROLE_ID and any(role.id == ALLOWED_ROLE_ID for role in member.roles))


async def reply(interaction: discord.Interaction, text: str) -> None:
    if interaction.response.is_done():
        await interaction.followup.send(text, ephemeral=True)
    else:
        await interaction.response.send_message(text, ephemeral=True)


def fmt_online(value: Optional[bool]) -> str:
    return "🟢 ONLINE" if value is True else "🔴 OFFLINE" if value is False else "⚪ UNBEKANNT"


async def get_snapshot() -> Snapshot:
    global latest
    if client is None:
        return Snapshot(error="HTTP-Client noch nicht bereit")
    latest = await client.fetch()
    return latest


class Dashboard(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Status", emoji="📡", style=discord.ButtonStyle.primary, custom_id="fs25:status")
    async def status(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(ephemeral=True, thinking=True)
        snap = await get_snapshot()
        details = f"\nHinweis: {snap.error}" if snap.error else ""
        await interaction.followup.send(f"**FS25:** {fmt_online(snap.online)}{details}", ephemeral=True)

    @discord.ui.button(label="Spieler", emoji="👥", style=discord.ButtonStyle.secondary, custom_id="fs25:players")
    async def players(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(ephemeral=True, thinking=True)
        snap = await get_snapshot()
        if snap.players_count is None and not snap.players:
            text = "Spielerliste derzeit nicht verfügbar. XML-Feed konfigurieren oder prüfen."
        else:
            count = str(snap.players_count) if snap.players_count is not None else "?"
            capacity = str(snap.max_players) if snap.max_players is not None else "?"
            names = ", ".join(discord.utils.escape_mentions(discord.utils.escape_markdown(n)) for n in snap.players)
            text = f"**Spieler online: {count}/{capacity}**\n{names or 'Keine Spielernamen im Feed.'}"
        await interaction.followup.send(text[:1900], ephemeral=True)

    @discord.ui.button(label="Ingame-Zeit", emoji="🕒", style=discord.ButtonStyle.secondary, custom_id="fs25:time")
    async def time(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(ephemeral=True, thinking=True)
        snap = await get_snapshot()
        ref_day = load("reference_day")
        ref_time = load("reference_time")
        text = (f"**Vom Feed:** Tag {snap.game_day or 'unbekannt'}, Uhrzeit {snap.game_time or 'unbekannt'}\n"
                f"**Manuelle Referenz:** {ref_day or 'nicht gesetzt'} · {ref_time or 'nicht gesetzt'}\n"
                "Die Referenz ist noch keine Änderung im FS25-Spiel.")
        await interaction.followup.send(text, ephemeral=True)

    @discord.ui.button(label="Server starten", emoji="▶️", style=discord.ButtonStyle.success, custom_id="fs25:start")
    async def start(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not is_admin(interaction.user):
            await reply(interaction, "Für den Serverstart benötigst du Administratorrechte oder die konfigurierte Bot-Rolle.")
            return
        if not START_SERVICE:
            await reply(interaction, "Start noch nicht eingerichtet. Setze FS25_START_SERVICE auf einen lokalen systemd-Dienst.")
            return
        if not re.fullmatch(r"[A-Za-z0-9_.@-]+\.service", START_SERVICE):
            await reply(interaction, "Ungültiger systemd-Dienstname in FS25_START_SERVICE.")
            return
        if start_lock.locked():
            await reply(interaction, "Ein Startvorgang läuft bereits.")
            return
        await interaction.response.defer(ephemeral=True, thinking=True)
        async with start_lock:
            snap = await get_snapshot()
            if snap.online is True:
                await interaction.followup.send("Server läuft bereits.", ephemeral=True)
                return
            if snap.online is None:
                await interaction.followup.send("Serverzustand unbekannt. Aus Sicherheitsgründen kein Startversuch.", ephemeral=True)
                return
            # Keine Shell-Ausführung: nur der explizit konfigurierte lokale Dienst.
            try:
                proc = await asyncio.create_subprocess_exec(
                    "systemctl", "start", START_SERVICE,
                    stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
                )
                _, stderr = await asyncio.wait_for(proc.communicate(), timeout=30)
                if proc.returncode == 0:
                    await interaction.followup.send("Startbefehl an systemd übergeben. Mit „Status“ den tatsächlichen Start prüfen.", ephemeral=True)
                else:
                    LOG.warning("systemctl start fehlgeschlagen (%s): %s", proc.returncode, stderr.decode(errors="replace")[:300])
                    await interaction.followup.send("Start fehlgeschlagen. Dienstname und lokale Berechtigungen prüfen.", ephemeral=True)
            except (OSError, asyncio.TimeoutError):
                await interaction.followup.send("Startbefehl konnte nicht abgeschlossen werden.", ephemeral=True)

    @discord.ui.button(label="Ausfall", emoji="📊", style=discord.ButtonStyle.secondary, custom_id="fs25:downtime")
    async def downtime(self, interaction: discord.Interaction, button: discord.ui.Button):
        offline_since = load("offline_since")
        last_downtime = load("last_downtime")
        if offline_since:
            elapsed = max(0, time.time() - float(offline_since))
            msg = f"Ausfall erkannt seit ungefähr **{elapsed / 60:.1f} Minuten**."
        elif last_downtime:
            msg = f"Letzter erkannter Ausfall: **{float(last_downtime) / 60:.1f} Minuten**."
        else:
            msg = "Bisher kein vollständig beobachteter Ausfall erfasst."
        await reply(interaction, msg + "\nAbweichungen durch Prüfintervall und Bot-Neustarts möglich.")


    @discord.ui.button(label="Zeitkorrektur", emoji="🧮", style=discord.ButtonStyle.secondary, custom_id="fs25:correction")
    async def correction(self, interaction: discord.Interaction, button: discord.ui.Button):
        downtime = load("last_downtime")
        if not downtime:
            await reply(interaction, "Noch kein abgeschlossener Ausfall erfasst. Keine Korrektur berechenbar.")
            return
        elapsed_minutes = float(downtime) / 60
        proposed_minutes = int(round(elapsed_minutes * TIME_SCALE))
        hours, minutes = divmod(proposed_minutes, 60)
        await reply(interaction,
                    f"**Nur Berechnung – noch keine Änderung im FS25-Spiel**\n"
                    f"Zuletzt beobachteter Ausfall: {elapsed_minutes:.1f} Echtzeit-Minuten.\n"
                    f"Angenommener Zeitfaktor: {TIME_SCALE:g}×.\n"
                    f"Möglicher Nachholbedarf: **{hours} Stunden {minutes} Minuten** Ingame-Zeit.\n"
                    "Achtung: Das setzt voraus, dass die Spielzeit in dieser Zeit fortlaufen sollte. "
                    "Reale Ausfallgrenzen sind durch das Prüfintervall ungenau.")


@bot.tree.command(name="panel", description="Zeigt das FS25-Bedienpanel an")
async def panel(interaction: discord.Interaction):
    embed = discord.Embed(title="🚜 FS25 Serververwaltung", description="Status, Spieler und Startfunktion. Administratorfunktionen sind geschützt.", color=discord.Color.green())
    await interaction.response.send_message(embed=embed, view=Dashboard())


@bot.tree.command(name="settime", description="Speichert eine manuelle Ingame-Datum/Uhrzeit-Referenz")
@app_commands.describe(tag="Ingame-Tag (1–31)", monat="Ingame-Monat (1–12)", stunde="Stunde (0–23)", minute="Minute (0–59)")
async def settime(interaction: discord.Interaction, tag: app_commands.Range[int, 1, 31], monat: app_commands.Range[int, 1, 12], stunde: app_commands.Range[int, 0, 23], minute: app_commands.Range[int, 0, 59]):
    if not is_admin(interaction.user):
        await reply(interaction, "Nur Administratoren bzw. die konfigurierte Rolle dürfen die Referenz setzen.")
        return
    store("reference_day", f"{tag:02d}.{monat:02d}")
    store("reference_time", f"{stunde:02d}:{minute:02d}")
    store("reference_at", str(time.time()))
    await reply(interaction, f"Referenz gespeichert: **{tag:02d}.{monat:02d} {stunde:02d}:{minute:02d}**.\n⚠️ Das ändert die Uhrzeit noch nicht im Spiel.")


@tasks.loop(seconds=POLL_SECONDS)
async def background_monitor():
    if client is None:
        return
    snap = await get_snapshot()
    current = snap.online
    if current is None:
        LOG.warning("FS25-Status unbekannt: %s", snap.error)
        return
    previous = load("previous_status")
    current_text = "online" if current else "offline"
    if previous == "online" and not current:
        store("offline_since", str(time.time()))
        LOG.warning("FS25-Ausfall erkannt")
    elif previous == "offline" and current:
        old = load("offline_since")
        if old:
            seconds = max(0.0, time.time() - float(old))
            store("last_downtime", str(seconds))
            store("offline_since", "")
            LOG.info("FS25 wieder online; beobachteter Ausfall %.1f Sekunden", seconds)
        else:
            LOG.info("FS25 wieder online; Ausfalldauer mangels Startzeit unbekannt")
    # Erster Status ist kein beobachteter Übergang.
    store("previous_status", current_text)


@background_monitor.before_loop
async def before_monitor():
    await bot.wait_until_ready()


@bot.event
async def on_ready():
    LOG.info("Discord-Bot angemeldet: %s", bot.user)


async def startup():
    global http, client
    http = aiohttp.ClientSession(headers={"User-Agent": "FS25-Discord-Prototype/0.1"})
    client = FS25Client(http)
    bot.add_view(Dashboard())
    # Auf eine Test-Guild begrenzt für sofortige Registrierung von Commands.
    if GUILD_ID:
        guild = discord.Object(id=GUILD_ID)
        bot.tree.copy_global_to(guild=guild)
        await bot.tree.sync(guild=guild)
    else:
        await bot.tree.sync()
    background_monitor.start()


async def shutdown():
    if background_monitor.is_running():
        background_monitor.cancel()
    if http:
        await http.close()


async def main():
    token = os.getenv("DISCORD_TOKEN", "").strip()
    if not token:
        raise SystemExit("DISCORD_TOKEN fehlt. Bitte in lokaler .env-Datei setzen.")
    async with bot:
        # setup_hook läuft nach Login und vor Gateway-Verbindung; für Sync/API korrekt.
        async def setup_hook():
            await startup()
        bot.setup_hook = setup_hook
        try:
            await bot.start(token)
        finally:
            await shutdown()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    asyncio.run(main())
