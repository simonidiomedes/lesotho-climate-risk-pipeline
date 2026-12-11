import csv
import sqlite3

conn = sqlite3.connect("climate.db")

conn.execute("""
    CREATE TABLE IF NOT EXISTS rainfall (
        district TEXT,
        date TEXT,
        rain_mm REAL,
        PRIMARY KEY (district, date)
    )
""")

with open("lesotho_rainfall.csv", newline="") as f:
    for row in csv.DictReader(f):
        rain = float(row["rain_mm"]) if row["rain_mm"] else None
        conn.execute(
            "INSERT OR REPLACE INTO rainfall VALUES (?, ?, ?)",
            (row["district"], row["date"], rain),
        )

conn.commit()

total = conn.execute("SELECT COUNT(*) FROM rainfall").fetchone()[0]
print(f"Database now holds {total} rows")
conn.close()