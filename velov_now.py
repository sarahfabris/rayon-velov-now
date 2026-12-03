"""How many Vélo'v stations are empty right now? One request, no key."""
from datetime import datetime, timezone

import requests

URL = "https://download.data.grandlyon.com/files/rdata/jcd_jcdecaux.jcdvelov/station_status.json"

response = requests.get(URL, timeout=30)
response.raise_for_status()
feed = response.json()

in_service = 0
empty = 0
for station in feed["data"]["stations"]:
    if station["is_installed"]:
        in_service += 1
        if station["num_bikes_available"] == 0:
            empty += 1

moment = datetime.fromtimestamp(feed["last_updated"], tz=timezone.utc)
print(f"Vélo'v at {moment:%Y-%m-%d %H:%M} UTC: {in_service} stations in service, {empty} empty")
