"""Collect daily weather for a list of cities from the Open-Meteo API, into a CSV."""
import argparse
import csv
import logging
import time

import requests

API_URL = "https://api.open-meteo.com/v1/forecast"
DAILY = ["temperature_2m_max", "temperature_2m_min", "precipitation_sum"]
RETRY_STATUSES = {429, 500, 502, 503, 504}
FIELDS = ["city", "date", "t_max", "t_min", "rain_mm"]
log = logging.getLogger("weather")


class WeatherError(Exception):
    """The API gave us nothing we can use for this city."""


def load_cities(path):
    with open(path, newline="", encoding="utf-8") as f:
        return [{"name": r["name"], "lat": float(r["lat"]), "lon": float(r["lon"])}
                for r in csv.DictReader(f)]


def build_params(city, days):
    return {"latitude": city["lat"], "longitude": city["lon"], "daily": ",".join(DAILY),
            "timezone": "auto", "forecast_days": days}


def fetch(city, days=7, timeout=10, retries=3, sleep=time.sleep):
    params = build_params(city, days)
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(API_URL, params=params, timeout=timeout)
        except (requests.ConnectionError, requests.Timeout) as err:
            problem = type(err).__name__
        else:
            if response.status_code == 200:
                return response.json()
            if response.status_code not in RETRY_STATUSES:
                raise WeatherError(f"{city['name']}: HTTP {response.status_code} "
                                   f"{response.text[:70]}")
            problem = f"HTTP {response.status_code}"
        if attempt < retries:
            wait = 2 ** attempt
            log.warning("%s: %s, retry %d in %d s", city["name"], problem, attempt,
                        wait)
            sleep(wait)
    raise WeatherError(f"{city['name']}: gave up after {retries} attempts ({problem})")


def parse_daily(city, data):
    d = data["daily"]
    days = zip(d["time"], d["temperature_2m_max"], d["temperature_2m_min"],
               d["precipitation_sum"])
    return [{"city": city["name"], "date": day, "t_max": hi, "t_min": lo,
             "rain_mm": rain} for day, hi, lo, rain in days]


def write_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cities", default="cities.csv")
    parser.add_argument("--out", default="weather.csv")
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--timeout", type=float, default=10)
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)-7s %(message)s")

    rows, failed = [], []
    cities = load_cities(args.cities)
    for city in cities:
        try:
            rows += parse_daily(city, fetch(city, args.days, args.timeout))
        except WeatherError as err:
            log.error("%s", err)
            failed.append(city["name"])
    write_csv(rows, args.out)
    log.info("saved %d rows for %d of %d cities to %s",
             len(rows), len(cities) - len(failed), len(cities), args.out)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
