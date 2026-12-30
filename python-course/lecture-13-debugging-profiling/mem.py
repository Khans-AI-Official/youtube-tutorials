"""Where does the memory go? Two ways to count the words in five books."""
import sys
import tracemalloc
from collections import Counter
from pathlib import Path

BOOKS = sorted(Path("books").glob("*.txt"))


def all_at_once():
    texts = [p.read_text(encoding="utf-8") for p in BOOKS]
    words = [w.lower() for text in texts for w in text.split()]
    if "--where" in sys.argv:
        for stat in tracemalloc.take_snapshot().statistics("lineno")[:3]:
            print("   ", stat)
    return Counter(words)


def line_by_line():
    counts = Counter()
    for p in BOOKS:
        with open(p, encoding="utf-8") as f:
            for line in f:
                counts.update(w.lower() for w in line.split())
    return counts


for fn in (all_at_once, line_by_line):
    tracemalloc.start()
    counts = fn()
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    words = sum(counts.values())
    print(f"{fn.__name__:<13} {words:,} words, peak {peak / 1e6:.1f} MB")
