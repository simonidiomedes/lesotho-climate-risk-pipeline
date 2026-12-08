import csv
import json
from urllib.parse import urlencode
from urllib.request import urlopen

params = {
    "latitude": -29.31,
    "longitude": 27.48,
    "daily": "precipitation_sum",
    "past_days": 30,
    "forecast_days": 0,
    "timezone": "Africa/Maseru",
}
url = "https://api.open-meteo.com/v1/forecast?" + urlencode(params)

with urlopen(url, timeout=30) as response:
    daily = json.load(response)["daily"]

with open("maseru_rainfall.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["date", "rain_mm"])
    writer.writerows(zip(daily["time"], daily["precipitation_sum"]))

print(f"Saved {len(daily['time'])} days")