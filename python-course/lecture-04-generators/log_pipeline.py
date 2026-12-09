"""Stream the NASA log through a generator pipeline: one line in memory at a time."""
import time
import tracemalloc
from collections import Counter
from logparse import parse_line

def read_lines(path):
    with open(path, encoding="latin-1") as f:
        for line in f:                             # a file is already a lazy iterator
            yield line

def parse(lines, skipped):
    for line in lines:
        record = parse_line(line)
        if record is None:
            skipped.append(line)                   # keep broken lines to look at later
            continue
        yield record

def only_errors(records):
    return (r for r in records if r["status"] >= 400)

tracemalloc.start()
t0 = time.perf_counter()

skipped = []
records = parse(read_lines("data/access_log_Jul95"), skipped)
per_hour = Counter(r["hour"] for r in only_errors(records))

secs = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()

print(f"errors found:  {sum(per_hour.values()):,}")
print(f"lines skipped: {len(skipped)}  {skipped}")
print(f"time:          {secs:.1f} s")
print(f"peak memory:   {peak / 1e6:.2f} MB")
print("\nerrors per hour of the day (server time, UTC-4):")
for hour in range(24):
    n = per_hour[hour]
    print(f"  {hour:02d}:00  {n:>4}  {'#' * (n // 40)}")
