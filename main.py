import time
import requests
from bs4 import BeautifulSoup

def check_server_status():
   html = '<div class="status-indicator online"><span>ONLINE</span></div>'
   soup = BeautifulSoup(html, "html.parser")
   element = soup.find("div", class_="status-indicator")
   print(element.text)

def starting_routine():
    server_starting = True
    server_online = False
    attempts = 0

    while server_starting and not server_online:
        print("FS25 Discord Bot wird gestartet...")
        attempts += 1
        if attempts < 5:
            server_online = check_server_status()
            time.sleep(30)
        else:
            print(f"Serverstart fehlgeschlagen. Anzahl Starversuche: {attempts}")
            break

def monitor_server():
    previous_status = None
    offline_time = None

    while True:
        current_status = check_server_status()

        if previous_status is not None and previous_status != current_status:
            print(f"Status hat sich geändert! Derzeitiger Status ist: {current_status}")

            if not current_status:
                offline_time = time.time()
                print("Serverausfall erkannt!")

            elif current_status and offline_time is not None:
                online_time = time.time()

                downtime = online_time - offline_time

                print(f"Server wieder online! Ausfallzeit: {downtime:.2f} Sekunden")

                offline_time = None

        previous_status = current_status
        time.sleep(60)
         
starting_routine()
