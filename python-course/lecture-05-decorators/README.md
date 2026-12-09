# Lecture 5: Functions as objects and decorators

Advanced Programming in Python, Khan's AI. Code from the video, tested with Python 3.12.

| File | What it shows |
|---|---|
| `timer.py` | `@timer`: prints how long each call takes, with `functools.wraps` and `*args, **kwargs` |
| `retry.py` | `@retry(times=3, delay=0.5)`: a decorator with arguments that retries on `ConnectionError` |
| `fib.py` | plain recursive Fibonacci against `@functools.lru_cache`, timed on `fib(35)` |
| `repl_sessions.md` | the REPL sessions from the video, with their real output |

Run with `python timer.py`, `python retry.py` and `python fib.py`. No packages to install.

Results from the video (your times will differ, the values will not):

| | result | time |
|---|---|---|
| `slow_sum(10_000_000)` | 49999995000000 | 0.3615 s |
| `fib(35)` | 9227465 | 0.978376 s |
| `fib_cached(35)` | 9227465 | 0.000027 s |

Calls needed for `fib(30)`: 2,692,537 without a cache, 31 with `@lru_cache`.
