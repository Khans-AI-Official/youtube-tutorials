# Lecture 14: NumPy and vectorisation

Advanced Programming in Python, Khan's AI. Code from the video, tested with Python 3.12 and NumPy 2.6.

| File | What it shows |
|---|---|
| `sensors.py` | 1,000 sensors x 1,000 readings, simulated with a seeded `default_rng`; per-sensor mean, standard deviation, min, max and glitch count, once with Python loops and once with NumPy, timed with `timeit` and checked with `np.allclose` |
| `repl_sessions.md` | the REPL sessions from the video (dtypes, shapes, broadcasting, masks, axes, random numbers) with their real output |

## Install and run

```
pip install -r requirements.txt
python sensors.py
python -m timeit -s "import sensors; rows = sensors.simulate().tolist()" "sensors.with_loops(rows)"
python -m timeit -s "import sensors; data = sensors.simulate()" "sensors.with_numpy(data)"
```

From the video:

```
same results: True
glitches removed: 1,037
hottest sensor: #483, mean 30.04 C
with_loops:  5 loops, best of 5: 89.9 msec per loop
with_numpy: 50 loops, best of 5: 7.36 msec per loop
```
