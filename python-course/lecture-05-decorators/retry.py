import functools
import time


def retry(times=3, delay=0.5):
    """Call func again if it raises, up to `times` attempts."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError as err:
                    print(f"attempt {attempt} failed: {err}")
                    if attempt == times:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator


calls = 0


@retry(times=3, delay=0.5)
def fetch_rates():
    """A fake network call: fails twice, then works."""
    global calls
    calls += 1
    if calls < 3:
        raise ConnectionError("server did not answer")
    return {"USD": 1.0, "PKR": 280.5}


if __name__ == "__main__":
    print(fetch_rates())
