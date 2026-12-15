"""Copy adult.data and inject malformed rows at fixed places, so every run gives the same file."""
import random

random.seed(8)
lines = open("data/adult.data").read().splitlines()
broken = [
    lambda s: s.replace(",", ";"),                       # wrong delimiter
    lambda s: ",".join(s.split(",")[:9]),                # truncated row
    lambda s: "abc," + ",".join(s.split(",")[1:]),       # age is not a number
    lambda s: s.split(",", 1)[0] + ", ," + s.split(",", 2)[2],  # empty workclass
    lambda s: ",".join(s.split(",")[:12] + [" -5"] + s.split(",")[13:]),  # negative hours
]
spots = sorted(random.sample(range(len(lines) - 1), 40))
for i, pos in enumerate(spots):
    lines[pos] = broken[i % len(broken)](lines[pos])
open("data/adult_dirty.data", "w").write("\n".join(lines) + "\n")
print(f"wrote data/adult_dirty.data: {len(lines):,} lines, {len(spots)} broken on purpose")
