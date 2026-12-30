# Lecture 12: Testing with pytest

Advanced Programming in Python, Khan's AI. Code from the video, tested with Python 3.12 and pytest 9.2.

| File | What it shows |
|---|---|
| `weather.py` | the weather collector from Lecture 11, the code under test |
| `tests/test_weather.py` | 9 tests: a fixture, `tmp_path`, `parametrize` over 429/500/503, `pytest.raises`, and `mock.patch` so no test touches the network |
| `tests/fixtures/peshawar.json` | a real Open-Meteo response, saved once and reused by the tests |
| `tests/test_first.py` | the first test file: why `0.1 + 0.2 == 0.3` fails, and `pytest.approx` |
| `tests/test_compass.py`, `compass.py` | the test-driven development example |
| `steps/` | the earlier versions from the video: `test_first_v1.py` (the failing float test), `compass_v0.py` (not written yet) and `compass_v1.py` (fails at 359 degrees) |
| `pytest.ini` | tells pytest where the tests are |
| `repl_sessions.md` | the REPL and terminal sessions from the video, with their real output |

## Install and run

```
pip install -r requirements.txt
pytest -q                                              # 18 tests
pytest -v tests/test_weather.py                        # the test names
pytest -q --cov=weather --cov-report=term-missing tests/test_weather.py
```

From the video:

```
18 passed in 0.16s

Name         Stmts   Miss  Cover   Missing
------------------------------------------
weather.py      63      1    98%   92
```

The tests never call the real API, so they pass offline. To see one of the TDD steps, copy it over `compass.py`, for example `cp steps/compass_v1.py compass.py`, and run `pytest -q tests/test_compass.py`.
