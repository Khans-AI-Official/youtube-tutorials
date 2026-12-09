import functools
import time


def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


@functools.lru_cache(maxsize=None)
def fib_cached(n):
    if n < 2:
        return n
    return fib_cached(n - 1) + fib_cached(n - 2)


for f in (fib, fib_cached):
    start = time.perf_counter()
    value = f(35)
    elapsed = time.perf_counter() - start
    print(f"{f.__name__}(35) = {value}  in {elapsed:.6f} s")

print(fib_cached.cache_info())
