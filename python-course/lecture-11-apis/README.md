# Lecture 11: Working with APIs and the web

Advanced Programming in Python, Khan's AI. Code from the video, tested with Python 3.12.

| File | What it shows |
|---|---|
| `weather.py` | the project: fetches a 7-day forecast for every city in a CSV from the free Open-Meteo API, with a timeout, retries with backoff on 429 and 5xx, and logging; writes one CSV |
| `cities.csv` | the 10 cities used in the video |
| `test_cities.csv` | one good city and one bad one, to show how a failure is reported |
| `requirements.txt` | `requests`, plus `pytest` and `pytest-cov` for Lecture 12 |
| `.gitignore` | keeps `.env` (API keys) and cache files out of Git |
| `repl_sessions.md` | the REPL and terminal sessions from the video, with their real output |

## Install

```
pip install -r requirements.txt
```

Open-Meteo needs no API key. The API key part of the lecture uses httpbin.org, which accepts any token:

```
export WEATHER_API_KEY=demo-key        # Windows PowerShell: $env:WEATHER_API_KEY="demo-key"
```

## Run

```
python weather.py                                        # 10 cities -> weather.csv
python weather.py --cities test_cities.csv --out test.csv  # one city fails with HTTP 400, the other is saved
python weather.py --days 3 --timeout 5
```

From the run in the video (30 December 2026):

```
INFO    saved 70 rows for 10 of 10 cities to weather.csv
```

Weather data by Open-Meteo.com, https://open-meteo.com (CC BY 4.0).
