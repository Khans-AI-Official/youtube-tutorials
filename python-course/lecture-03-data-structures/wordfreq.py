"""Count every word in Pride and Prejudice three ways, and time each one."""
import re
import time
from collections import Counter

def load_words(path):
    text = open(path, encoding="utf-8-sig").read()
    start = text.index("*** START OF")
    end = text.index("*** END OF")
    body = text[text.index("\n", start):end]          # only the book, no licence text
    return re.findall(r"[a-z]+(?:'[a-z]+)?", body.lower())

def count_with_list(words):
    pairs = []                                        # [[word, count], ...]
    for w in words:
        for pair in pairs:                            # scan the whole list
            if pair[0] == w:
                pair[1] += 1
                break
        else:
            pairs.append([w, 1])
    return pairs

def count_with_dict(words):
    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    return counts

def count_with_counter(words):
    return Counter(words)

words = load_words("data/pride_and_prejudice.txt")
print(f"words in the book: {len(words):,}")

for fn in (count_with_list, count_with_dict, count_with_counter):
    best = float("inf")
    for _ in range(3):                                # best of 3 runs
        t0 = time.perf_counter()
        result = fn(words)
        best = min(best, time.perf_counter() - t0)
    print(f"{fn.__name__:<20} {len(result):>6,} unique words   {best:>8.4f} s")

counts = Counter(words)
print("\nmain characters:")
for name in ["elizabeth", "darcy", "jane", "bingley", "wickham"]:
    print(f"  {name:<10} {counts[name]:>4}")

top = counts.most_common(10)
print("\nmost common words:")
for word, n in top:
    print(f"  {word:<6} {n:>5,}")
