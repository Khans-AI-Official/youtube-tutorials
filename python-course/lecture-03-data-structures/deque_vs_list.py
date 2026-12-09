"""Add 100,000 items to the FRONT: list.insert(0, x) vs deque.appendleft(x)."""
import time
from collections import deque

N = 100_000

t0 = time.perf_counter()
items = []
for i in range(N):
    items.insert(0, i)
t_list = time.perf_counter() - t0

t0 = time.perf_counter()
d = deque()
for i in range(N):
    d.appendleft(i)
t_deque = time.perf_counter() - t0

print(f"list.insert(0, x):  {t_list:.3f} s")
print(f"deque.appendleft(x): {t_deque:.3f} s")
print(f"deque is {t_list / t_deque:.0f}x faster")
