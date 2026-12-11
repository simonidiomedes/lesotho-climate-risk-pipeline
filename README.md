\# Lesotho Climate Risk Pipeline



A data engineering project that collects daily rainfall data for the 10 districts of Lesotho. The long-term goal is to turn it into drought and flood risk indicators.



\## Status



Work in progress. Built step by step, with each step committed as it is finished.



\## What it does now



\- Calls the free Open-Meteo weather API for each district

\- Collects the last 30 days of daily rainfall (mm)

\- Skips a district if its request fails, so the others still run

\- Saves the results to `lesotho\_rainfall.csv`

\- Loads the results into a SQLite database (`climate.db`), keeping history without duplicates
\- Loads the results into a SQLite database (`climate.db`), keeping history without duplicates



\## How to run it



You need Python 3 installed. No extra packages are needed.



&#x20;      python ingest.py
    python load.py



\## Data source



\[Open-Meteo](https://open-meteo.com/). These are model estimates for each district's main town, not readings from local rain gauges.



\## Known limitations



\- - The CSV is overwritten on every run, but the SQLite database keeps the full history
- The pipeline must be run manually for now

\- Only rainfall is collected so far



\## Roadmap


\- \[ ]- [x] Store history in a database instead of overwriting a file (SQLite for now, PostgreSQL later)

\- \[ ] Add temperature and river flow data

\- \[ ] Clean and model the data with dbt

\- \[ ] Schedule daily runs

\- \[ ] Add data quality checks and tests

\- \[ ] Containerise with Docker

\- \[ ] Build a dashboard

\- \[ ] Add anomaly detection



\## About



Built by Diomedes Isheanesu Simoni, BSc AI, ML and Data Science student, as a hands-on data engineering project. 

