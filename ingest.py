import csv
import json
from urllib.parse import urlencode
from urllib.request import urlopen

# Approximate latitude and longitude of each district's main town
DISTRICTS = {
    "Maseru": (-29.31, 27.48),
    "Berea": (-29.15, 27.74),
    "Leribe": (-28.87, 28.05),
    "Butha-Buthe": (-28.77, 28.25),
    "Mokhotlong": (-29.29, 29.07),
    "Thaba-Tseka": (-29.52, 28.61),
    "Qachas Nek": (-30.12, 28.68),
    "Quthing": (-30.40, 27.70),
    "Mohales Hoek": (-30.15, 27.48),
    "Mafeteng": (-29.82, 27.24),
}

rows = []

for name, (lat, lon) in DISTRICTS.items():
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "precipitation_sum",
        "past_days": 30,
        "forecast_days": 0,
        "timezone": "Africa/Maseru",
    }
    url = "https://api.open-meteo.com/v1/forecast?" + urlencode(params)

    try:
        with urlopen(url, timeout=30) as response:
            daily = json.load(response)["daily"]
    except Exception as error:
        print(f"Skipped {name}: {error}")
        continue

    for day, rain in zip(daily["time"], daily["precipitation_sum"]):
        rows.append([name, day, rain])
    print(f"Fetched {name}")

with open("lesotho_rainfall.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["district", "date", "rain_mm"])
    writer.writerows(rows)

print(f"Saved {len(rows)} rows")