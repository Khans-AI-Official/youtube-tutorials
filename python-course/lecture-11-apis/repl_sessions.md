# REPL sessions from Lecture 11

Typed into the Python 3.12 REPL or the terminal, in `~/projects/weather`, on 30 December 2026. Output is copied from the real run. Weather values and timings will differ when you run it.

The API key used in the video is a demo value set with `export WEATHER_API_KEY=...` before starting Python. httpbin.org/bearer accepts any token.

## HTTP basics

```python
>>> import requests
>>> API = "https://api.open-meteo.com/v1/forecast"
>>> r = requests.get(API, params={"latitude": 34.01, "longitude": 71.58, "current": "temperature_2m,wind_speed_10m", "timezone": "auto"}, timeout=10)
>>> r.status_code, r.reason
(200, 'OK')
>>> r.headers["Content-Type"]
'application/json; charset=utf-8'
>>> r.url
'https://api.open-meteo.com/v1/forecast?latitude=34.01&longitude=71.58&current=temperature_2m%2Cwind_speed_10m&timezone=auto'
>>> data = r.json()
>>> type(data)
<class 'dict'>
>>> data["current"]
{'time': '2026-12-30T18:15', 'interval': 900, 'temperature_2m': 8.1, 'wind_speed_10m': 3.1}
>>> p = requests.post("https://httpbin.org/post", json={"city": "Peshawar", "days": 7}, timeout=10)
>>> p.status_code, p.request.method, p.request.headers["Content-Type"]
(200, 'POST', 'application/json')
>>> p.json()["json"]
{'city': 'Peshawar', 'days': 7}
>>> bad = requests.get("https://httpbin.org/status/404", timeout=10)
>>> bad.status_code, bad.ok
(404, False)
>>> try:
...     bad.raise_for_status()
... except requests.HTTPError as err:
...     print("HTTPError:", err)
...
HTTPError: 404 Client Error: Not Found for url: https://httpbin.org/status/404
```

## Parameters and timeouts

```python
>>> params = {"latitude": 33.69, "longitude": 73.06, "daily": "temperature_2m_max", "forecast_days": 3, "timezone": "auto"}
>>> r = requests.get(API, params=params, timeout=10)
>>> r.url
'https://api.open-meteo.com/v1/forecast?latitude=33.69&longitude=73.06&daily=temperature_2m_max&forecast_days=3&timezone=auto'
>>> r.json()["daily"]
{'time': ['2026-12-30', '2026-12-31', '2027-01-01'], 'temperature_2m_max': [14.3, 15.7, 17.0]}
>>> import time
>>> start = time.perf_counter()
>>> try:
...     requests.get("https://httpbin.org/delay/10", timeout=2)
... except requests.Timeout as err:
...     print(type(err).__name__, "after", round(time.perf_counter() - start, 1), "s")
...
ReadTimeout after 2.8 s
>>> r = requests.get("https://httpbin.org/delay/1", timeout=(3.05, 5))
>>> r.status_code, round(r.elapsed.total_seconds(), 1)
(200, 1.7)
```

## Rate limits and retries

```python
>>> r = requests.get("https://httpbin.org/status/429", timeout=10)
>>> r.status_code, r.reason
(429, 'Too Many Requests')
>>> def get_with_retry(url, retries=3):
...     for attempt in range(1, retries + 1):
...         r = requests.get(url, timeout=10)
...         if r.status_code not in (429, 500, 502, 503, 504):
...             return r
...         print(f"attempt {attempt}: {r.status_code}")
...         if attempt < retries:
...             time.sleep(2 ** attempt)
...     return r
...
>>> start = time.perf_counter()
>>> get_with_retry("https://httpbin.org/status/503").status_code
attempt 1: 503
attempt 2: 503
attempt 3: 503
503
>>> round(time.perf_counter() - start, 1)
8.4
>>> get_with_retry("https://httpbin.org/status/200").status_code
200
```

## API keys

```python
>>> import os
>>> r = requests.get("https://httpbin.org/bearer", timeout=10)
>>> r.status_code
401
>>> key = os.environ["WEATHER_API_KEY"]
>>> key[:5] + "..."
'demo-...'
>>> r = requests.get("https://httpbin.org/bearer", headers={"Authorization": f"Bearer {key}"}, timeout=10)
>>> r.status_code, r.json()["authenticated"]
(200, True)
>>> os.environ.get("OTHER_API_KEY")
>>> try:
...     os.environ["OTHER_API_KEY"]
... except KeyError as err:
...     print("KeyError:", err)
...
KeyError: 'OTHER_API_KEY'
```

## Pagination

```python
>>> r = requests.get("https://jsonplaceholder.typicode.com/posts", params={"_page": 1, "_limit": 25}, timeout=10)
>>> len(r.json()), r.json()[0]["id"], r.json()[-1]["id"]
(25, 1, 25)
>>> r.links["next"]["url"]
'https://jsonplaceholder.typicode.com/posts?_page=2&_limit=25'
>>> url = "https://jsonplaceholder.typicode.com/posts?_page=1&_limit=25"
>>> posts, pages = [], 0
>>> while url:
...     r = requests.get(url, timeout=10)
...     posts += r.json()
...     pages += 1
...     url = r.links.get("next", {}).get("url")
...
>>> pages, len(posts), posts[-1]["id"]
(4, 100, 100)
```

## Saving API data

```python
>>> import json
>>> from pathlib import Path
>>> r = requests.get(API, params={"latitude": 34.008, "longitude": 71.578, "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum", "timezone": "auto", "forecast_days": 7}, timeout=10)
>>> Path("tests/fixtures/peshawar.json").write_text(json.dumps(r.json(), indent=2), encoding="utf-8")
883
>>> saved = json.loads(Path("tests/fixtures/peshawar.json").read_text(encoding="utf-8"))
>>> saved["daily"]["time"][0], saved["daily"]["temperature_2m_max"][0], saved["daily_units"]["temperature_2m_max"]
('2026-12-30', 14.2, '°C')
```

## Project: the weather collector

```console
$ cat cities.csv
name,lat,lon
Peshawar,34.008,71.578
Islamabad,33.693,73.065
Lahore,31.558,74.351
Karachi,24.861,67.010
Quetta,30.188,67.012
Abbottabad,34.146,73.211
Mingora,34.776,72.361
Dubai,25.077,55.309
London,51.509,-0.126
Tokyo,35.690,139.692
$ python weather.py
INFO    saved 70 rows for 10 of 10 cities to weather.csv
$ head -n 5 weather.csv
city,date,t_max,t_min,rain_mm
Peshawar,2026-12-30,14.2,1.9,0.0
Peshawar,2026-12-31,15.8,3.1,0.0
Peshawar,2027-01-01,16.5,4.5,0.0
Peshawar,2027-01-02,11.2,6.7,0.0
$ wc -l weather.csv
71 weather.csv
$ cat test_cities.csv
name,lat,lon
Peshawar,34.008,71.578
Nowhere,999,0
$ python weather.py --cities test_cities.csv --out test.csv
ERROR   Nowhere: HTTP 400 {"reason":"Latitude must be in range of -90 to 90°. Given: 999.0.","er
INFO    saved 7 rows for 1 of 2 cities to test.csv
$ python weather.py --cities test_cities.csv --out test.csv --timeout 0.001
WARNING Peshawar: ConnectTimeout, retry 1 in 2 s
WARNING Peshawar: ConnectTimeout, retry 2 in 4 s
ERROR   Peshawar: gave up after 3 attempts (ConnectTimeout)
WARNING Nowhere: ConnectTimeout, retry 1 in 2 s
WARNING Nowhere: ConnectTimeout, retry 2 in 4 s
ERROR   Nowhere: gave up after 3 attempts (ConnectTimeout)
INFO    saved 0 rows for 0 of 2 cities to test.csv
$ cat .gitignore
.env
__pycache__/
.pytest_cache/
.coverage
```
