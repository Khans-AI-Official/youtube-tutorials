"""Tests for weather.py. No network: every API call is mocked."""
import json
from pathlib import Path
from unittest import mock

import pytest
import requests

import weather

FIXTURES = Path(__file__).parent / "fixtures"
PESHAWAR = {"name": "Peshawar", "lat": 34.008, "lon": 71.578}


@pytest.fixture
def peshawar_data():
    """A real Open-Meteo response, saved in Lecture 11."""
    return json.loads((FIXTURES / "peshawar.json").read_text(encoding="utf-8"))


def fake_response(status, data=None, text=""):
    response = mock.Mock(status_code=status, text=text)
    response.json.return_value = data
    return response


def test_build_params():
    params = weather.build_params(PESHAWAR, days=3)
    assert params["latitude"] == 34.008
    assert params["forecast_days"] == 3
    assert params["daily"] == "temperature_2m_max,temperature_2m_min,precipitation_sum"


def test_parse_daily(peshawar_data):
    rows = weather.parse_daily(PESHAWAR, peshawar_data)
    assert len(rows) == 7
    assert rows[0]["city"] == "Peshawar"
    assert rows[0]["date"] == peshawar_data["daily"]["time"][0]
    assert rows[0]["t_max"] == peshawar_data["daily"]["temperature_2m_max"][0]
    assert rows[0]["t_min"] == peshawar_data["daily"]["temperature_2m_min"][0]


def test_load_cities(tmp_path):
    path = tmp_path / "cities.csv"
    path.write_text("name,lat,lon\nPeshawar,34.008,71.578\n", encoding="utf-8")
    assert weather.load_cities(path) == [PESHAWAR]


@pytest.mark.parametrize("status", [429, 500, 503])
def test_fetch_retries_then_succeeds(status, peshawar_data):
    replies = [fake_response(status), fake_response(200, peshawar_data)]
    waits = []
    with mock.patch("weather.requests.get", side_effect=replies) as get:
        data = weather.fetch(PESHAWAR, sleep=waits.append)
    assert data == peshawar_data
    assert get.call_count == 2
    assert waits == [2]


def test_fetch_gives_up_after_timeouts():
    with mock.patch("weather.requests.get", side_effect=requests.Timeout):
        with pytest.raises(weather.WeatherError, match="gave up after 3 attempts"):
            weather.fetch(PESHAWAR, sleep=lambda seconds: None)


def test_fetch_does_not_retry_a_bad_request():
    reply = fake_response(400, text='{"reason": "Latitude must be in range"}')
    with mock.patch("weather.requests.get", return_value=reply) as get:
        with pytest.raises(weather.WeatherError, match="HTTP 400"):
            weather.fetch(PESHAWAR)
    assert get.call_count == 1


def test_main_writes_csv_and_reports_failures(tmp_path, peshawar_data):
    cities = tmp_path / "cities.csv"
    cities.write_text("name,lat,lon\nPeshawar,34.008,71.578\nNowhere,999,0\n",
                      encoding="utf-8")
    out = tmp_path / "weather.csv"
    replies = [fake_response(200, peshawar_data), fake_response(400, text="bad")]
    with mock.patch("weather.requests.get", side_effect=replies):
        code = weather.main(["--cities", str(cities), "--out", str(out)])
    assert code == 1
    lines = out.read_text(encoding="utf-8").splitlines()
    assert lines[0] == "city,date,t_max,t_min,rain_mm"
    assert len(lines) == 8
