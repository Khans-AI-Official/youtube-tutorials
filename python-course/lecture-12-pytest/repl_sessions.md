# Sessions from Lecture 12

Typed into the Python 3.12 REPL or the terminal, in `~/projects/weather`, with pytest 9.2.0 and pytest-cov 7.1.0. Output is copied from the real run.

## Mocking in the REPL

```python
>>> from unittest import mock
>>> fake = mock.Mock()
>>> fake.status_code = 200
>>> fake.json.return_value = {"daily": "pretend data"}
>>> fake.json()
{'daily': 'pretend data'}
>>> fake.json.call_count
1
>>> flaky = mock.Mock(side_effect=[TimeoutError("too slow"), "second answer"])
>>> try:
...     flaky()
... except TimeoutError as err:
...     print("first call:", err)
...
first call: too slow
>>> flaky()
'second answer'
>>> flaky.call_count
2
>>> import weather
>>> with mock.patch("weather.requests.get", return_value=fake) as get:
...     data = weather.fetch({"name": "Peshawar", "lat": 34.008, "lon": 71.578})
...
>>> data
{'daily': 'pretend data'}
>>> get.call_args.kwargs["timeout"], get.call_args.kwargs["params"]["latitude"]
(10, 34.008)
```

## All nine tests

```console
$ pytest -q tests/test_weather.py
.........                                                                [100%]
9 passed in 0.16s
```

## After breaking `parse_daily` on purpose (t_max and t_min swapped)

```console
$ pytest -q tests/test_weather.py
.F.......                                                                [100%]
=================================== FAILURES ===================================
_______________________________ test_parse_daily _______________________________

peshawar_data = {'latitude': 33.989452, 'longitude': 71.57304, 'generationtime_ms': 0.049114227294921875, 'utc_offset_seconds': 18000, ...}

    def test_parse_daily(peshawar_data):
        rows = weather.parse_daily(PESHAWAR, peshawar_data)
        assert len(rows) == 7
        assert rows[0]["city"] == "Peshawar"
        assert rows[0]["date"] == peshawar_data["daily"]["time"][0]
>       assert rows[0]["t_max"] == peshawar_data["daily"]["temperature_2m_max"][0]
E       assert 1.9 == 14.2

tests/test_weather.py:39: AssertionError
=========================== short test summary info ============================
FAILED tests/test_weather.py::test_parse_daily - assert 1.9 == 14.2
1 failed, 8 passed in 0.20s
```

## test_first.py with a plain float comparison (steps/test_first_v1.py)

```console
$ pytest -v --no-header tests/test_first.py
============================= test session starts ==============================
collecting ... collected 3 items

tests/test_first.py::test_add_numbers PASSED                             [ 33%]
tests/test_first.py::test_add_strings PASSED                             [ 66%]
tests/test_first.py::test_add_floats FAILED                              [100%]

=================================== FAILURES ===================================
_______________________________ test_add_floats ________________________________

    def test_add_floats():
>       assert add(0.1, 0.2) == 0.3
E       assert 0.30000000000000004 == 0.3
E        +  where 0.30000000000000004 = add(0.1, 0.2)

tests/test_first.py:14: AssertionError
=========================== short test summary info ============================
FAILED tests/test_first.py::test_add_floats - assert 0.30000000000000004 == 0.3
========================= 1 failed, 2 passed in 0.03s ==========================
```

## test_first.py with pytest.approx

```console
$ pytest -v --no-header tests/test_first.py
============================= test session starts ==============================
collecting ... collected 3 items

tests/test_first.py::test_add_numbers PASSED                             [ 33%]
tests/test_first.py::test_add_strings PASSED                             [ 66%]
tests/test_first.py::test_add_floats PASSED                              [100%]

============================== 3 passed in 0.02s ===============================
```

## The test names

```console
$ pytest -v --no-header tests/test_weather.py
============================= test session starts ==============================
collecting ... collected 9 items

tests/test_weather.py::test_build_params PASSED                          [ 11%]
tests/test_weather.py::test_parse_daily PASSED                           [ 22%]
tests/test_weather.py::test_load_cities PASSED                           [ 33%]
tests/test_weather.py::test_fetch_retries_then_succeeds[429] PASSED      [ 44%]
tests/test_weather.py::test_fetch_retries_then_succeeds[500] PASSED      [ 55%]
tests/test_weather.py::test_fetch_retries_then_succeeds[503] PASSED      [ 66%]
tests/test_weather.py::test_fetch_gives_up_after_timeouts PASSED         [ 77%]
tests/test_weather.py::test_fetch_does_not_retry_a_bad_request PASSED    [ 88%]
tests/test_weather.py::test_main_writes_csv_and_reports_failures PASSED  [100%]

============================== 9 passed in 0.15s ===============================
```

## With the network switched off: the tests still pass

```console
$ HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 pytest -q tests/test_weather.py
.........                                                                [100%]
9 passed in 0.14s
```

## The real program with the network switched off

```console
$ HTTPS_PROXY=http://127.0.0.1:9 python weather.py --cities test_cities.csv --out test.csv
WARNING Peshawar: ProxyError, retry 1 in 2 s
WARNING Peshawar: ProxyError, retry 2 in 4 s
ERROR   Peshawar: gave up after 3 attempts (ProxyError)
WARNING Nowhere: ProxyError, retry 1 in 2 s
WARNING Nowhere: ProxyError, retry 2 in 4 s
ERROR   Nowhere: gave up after 3 attempts (ProxyError)
INFO    saved 0 rows for 0 of 2 cities to test.csv
```

## Coverage

```console
$ pytest -q --cov=weather --cov-report=term-missing tests/test_weather.py
.........                                                                [100%]
================================ tests coverage ================================
_______________ coverage: platform linux, python 3.12.16-final-0 _______________

Name         Stmts   Miss  Cover   Missing
------------------------------------------
weather.py      63      1    98%   92
------------------------------------------
TOTAL           63      1    98%
9 passed in 0.69s
```

## TDD step 1: compass.py raises NotImplementedError (steps/compass_v0.py)

```console
$ pytest -q --tb=short tests/test_compass.py
FFFFFF                                                                   [100%]
=================================== FAILURES ===================================
______________________________ test_compass[0-N] _______________________________
tests/test_compass.py:10: in test_compass
    assert compass(degrees) == expected
           ^^^^^^^^^^^^^^^^
compass.py:5: in compass
    raise NotImplementedError
E   NotImplementedError
_____________________________ test_compass[44-NE] ______________________________
tests/test_compass.py:10: in test_compass
    assert compass(degrees) == expected
           ^^^^^^^^^^^^^^^^
compass.py:5: in compass
    raise NotImplementedError
E   NotImplementedError
______________________________ test_compass[90-E] ______________________________
tests/test_compass.py:10: in test_compass
    assert compass(degrees) == expected
           ^^^^^^^^^^^^^^^^
compass.py:5: in compass
    raise NotImplementedError
E   NotImplementedError
_____________________________ test_compass[180-S] ______________________________
tests/test_compass.py:10: in test_compass
    assert compass(degrees) == expected
           ^^^^^^^^^^^^^^^^
compass.py:5: in compass
    raise NotImplementedError
E   NotImplementedError
_____________________________ test_compass[225-SW] _____________________________
tests/test_compass.py:10: in test_compass
    assert compass(degrees) == expected
           ^^^^^^^^^^^^^^^^
compass.py:5: in compass
    raise NotImplementedError
E   NotImplementedError
_____________________________ test_compass[359-N] ______________________________
tests/test_compass.py:10: in test_compass
    assert compass(degrees) == expected
           ^^^^^^^^^^^^^^^^
compass.py:5: in compass
    raise NotImplementedError
E   NotImplementedError
=========================== short test summary info ============================
FAILED tests/test_compass.py::test_compass[0-N] - NotImplementedError
FAILED tests/test_compass.py::test_compass[44-NE] - NotImplementedError
FAILED tests/test_compass.py::test_compass[90-E] - NotImplementedError
FAILED tests/test_compass.py::test_compass[180-S] - NotImplementedError
FAILED tests/test_compass.py::test_compass[225-SW] - NotImplementedError
FAILED tests/test_compass.py::test_compass[359-N] - NotImplementedError
6 failed in 0.05s
```

## TDD step 2: the simplest version (steps/compass_v1.py)

```console
$ pytest -q --tb=short tests/test_compass.py
.....F                                                                   [100%]
=================================== FAILURES ===================================
_____________________________ test_compass[359-N] ______________________________
tests/test_compass.py:10: in test_compass
    assert compass(degrees) == expected
           ^^^^^^^^^^^^^^^^
compass.py:5: in compass
    return POINTS[round(degrees / 45)]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
=========================== short test summary info ============================
FAILED tests/test_compass.py::test_compass[359-N] - IndexError: list index ou...
1 failed, 5 passed in 0.03s
```

## TDD step 3: with % 8 (compass.py)

```console
$ pytest -q --tb=short tests/test_compass.py
......                                                                   [100%]
6 passed in 0.02s
```

## Every test in the project

```console
$ pytest -q
..................                                                       [100%]
18 passed in 0.16s
```

