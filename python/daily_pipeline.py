import csv
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=31.5204&longitude=74.3587"
    "&current=temperature_2m,relative_humidity_2m,"
    "wind_speed_10m"
)

response = urllib.request.urlopen(URL, timeout=30)
data = json.loads(response.read())

weather = data["current"]

record = {
    "date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
    "city": "Lahore",
    "temperature": weather["temperature_2m"],
    "humidity": weather["relative_humidity_2m"],
    "wind_speed": weather["wind_speed_10m"]
}

assert record["temperature"] is not None
assert record["humidity"] is not None

output_dir = Path("data")
output_dir.mkdir(exist_ok=True)

filename = output_dir / f"weather_{record['date']}.csv"

with filename.open("w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=record.keys())
    writer.writeheader()
    writer.writerow(record)

print(f"Pipeline completed: {filename}")
print(record)