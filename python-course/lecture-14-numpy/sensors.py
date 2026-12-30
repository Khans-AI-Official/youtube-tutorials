"""One million simulated sensor readings: statistics with loops and with NumPy."""
import math
import timeit

import numpy as np

SENSORS, READINGS = 1_000, 1_000    # 1,000 x 1,000 = 1,000,000 values
GLITCH = 999.0                      # what a faulty sensor sends


def simulate(seed=7):
    rng = np.random.default_rng(seed)
    normal = rng.uniform(15, 30, size=(SENSORS, 1))    # each sensor's usual level
    data = normal + rng.normal(0, 0.8, size=(SENSORS, READINGS))
    data[rng.random((SENSORS, READINGS)) < 0.001] = GLITCH    # about 1 in 1,000
    return data


def with_loops(rows):
    results = []
    for row in rows:
        total, count, glitches = 0.0, 0, 0
        low, high = math.inf, -math.inf
        for x in row:
            if x == GLITCH:
                glitches += 1
                continue
            total += x
            count += 1
            if x < low:
                low = x
            if x > high:
                high = x
        mean = total / count
        squares = 0.0
        for x in row:
            if x != GLITCH:
                squares += (x - mean) ** 2
        results.append((mean, math.sqrt(squares / count), low, high, glitches))
    return results


def with_numpy(data):
    glitch = data == GLITCH
    clean = np.where(glitch, np.nan, data)
    return (np.nanmean(clean, axis=1), np.nanstd(clean, axis=1),
            np.nanmin(clean, axis=1), np.nanmax(clean, axis=1), glitch.sum(axis=1))


def main():
    data = simulate()
    rows = data.tolist()                # plain Python lists for the loops
    sensors, readings = data.shape
    print(f"{sensors:,} sensors x {readings:,} readings = {data.size:,} values")

    loop_s = min(timeit.repeat(lambda: with_loops(rows), number=1, repeat=3))
    numpy_s = min(timeit.repeat(lambda: with_numpy(data), number=1, repeat=3))

    loop = np.array(with_loops(rows))   # columns: mean, std, min, max, glitches
    fast = np.column_stack(with_numpy(data))
    print("same results:", np.allclose(loop, fast))

    mean, _, _, _, glitches = fast.T
    hot = mean.argmax()
    print(f"glitches removed: {int(glitches.sum()):,}")
    print(f"hottest sensor: #{hot}, mean {mean[hot]:.2f} C")
    print(f"Python loop: {loop_s:.3f} s")
    print(f"NumPy:       {numpy_s:.4f} s  ({loop_s / numpy_s:.0f}x faster)")


if __name__ == "__main__":
    main()
