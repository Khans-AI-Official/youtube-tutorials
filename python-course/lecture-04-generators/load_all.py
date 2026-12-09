"""The obvious way: read the whole log into a list first, then count errors per hour."""
import time
import tracemalloc
from collections import Counter
from logparse import parse_line

tracemalloc.start()
t0 = time.perf_counter()

with open("data/access_log_Jul95", encoding="latin-1") as f:
    lines = f.readlines()                          # all 1.9 million lines in memory at once

records = [parse_line(line) for line in lines]     # and a second list of 1.9 million dicts
per_hour = Counter(r["hour"] for r in records if r and r["status"] >= 400)

secs = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
print(f"lines read:   {len(lines):,}")
print(f"errors found: {sum(per_hour.values()):,}")
print(f"time:         {secs:.1f} s")
print(f"peak memory:  {peak / 1e6:,.0f} MB")
