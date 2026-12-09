# REPL sessions from Lecture 5

Typed into the Python 3.12 REPL. Output is copied from the real run.

## Functions are objects

```python
>>> def shout(text):
...     return text.upper() + "!"
...
>>> shout("hello")
'HELLO!'
>>> yell = shout
>>> yell("hi")
'HI!'
>>> yell is shout
True
>>> shout.__name__
'shout'
>>> type(shout)
<class 'function'>
>>> def whisper(text):
...     return text.lower() + "..."
...
>>> for f in [shout, whisper]:
...     print(f("Python"))
...
PYTHON!
python...
>>> def greet(style, name):
...     return style(f"hello {name}")
...
>>> greet(shout, "ali")
'HELLO ALI!'
>>> greet(whisper, "ALI")
'hello ali...'
```

## sorted, lambda, map and filter

```python
>>> words = ["banana", "kiwi", "apple", "fig", "cherry"]
>>> sorted(words)
['apple', 'banana', 'cherry', 'fig', 'kiwi']
>>> sorted(words, key=len)
['fig', 'kiwi', 'apple', 'banana', 'cherry']
>>> sorted(words, key=lambda w: w[-1])
['banana', 'apple', 'fig', 'kiwi', 'cherry']
>>> square = lambda x: x * x
>>> square(9)
81
>>> square.__name__
'<lambda>'
>>> prices = {"tea": 120, "coffee": 450, "juice": 250}
>>> sorted(prices, key=prices.get)
['tea', 'juice', 'coffee']
>>> max(prices, key=prices.get)
'coffee'
>>> list(map(len, words))
[6, 4, 5, 3, 6]
>>> list(filter(lambda w: len(w) > 4, words))
['banana', 'apple', 'cherry']
>>> [w for w in words if len(w) > 4]
['banana', 'apple', 'cherry']
```

## A closure without nonlocal (the error)

```python
>>> def make_counter():
...     count = 0
...     def increment():
...         count += 1
...         return count
...     return increment
...
>>> c = make_counter()
>>> c()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<stdin>", line 4, in increment
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```

## Closures with nonlocal

```python
>>> def make_counter():
...     count = 0
...     def increment():
...         nonlocal count
...         count += 1
...         return count
...     return increment
...
>>> c = make_counter()
>>> c()
1
>>> c()
2
>>> c()
3
>>> d = make_counter()
>>> d()
1
>>> c.__closure__[0].cell_contents
3
>>> def multiplier(n):
...     return lambda x: x * n
...
>>> double = multiplier(2)
>>> triple = multiplier(3)
>>> double(10), triple(10)
(20, 30)
```

## A first decorator, and its bug

```python
>>> import time
>>> def timer(func):
...     def wrapper():
...         start = time.perf_counter()
...         func()
...         print(f"took {time.perf_counter() - start:.4f} s")
...     return wrapper
...
>>> def work():
...     time.sleep(0.2)
...     return "done"
...
>>> work = timer(work)
>>> work()
took 0.2003 s
>>> print(work())
took 0.2002 s
None
```

## The fixed timer, with @ syntax

```python
>>> import time
>>> def timer(func):
...     def wrapper(*args, **kwargs):
...         start = time.perf_counter()
...         result = func(*args, **kwargs)
...         print(f"{func.__name__} took {time.perf_counter() - start:.4f} s")
...         return result
...     return wrapper
...
>>> @timer
... def add(a, b):
...     time.sleep(0.1)
...     return a + b
...
>>> add(2, 3)
add took 0.1002 s
5
>>> add.__name__
'wrapper'
```

## functools.wraps

```python
>>> import functools, time
>>> def timer(func):
...     @functools.wraps(func)
...     def wrapper(*args, **kwargs):
...         start = time.perf_counter()
...         result = func(*args, **kwargs)
...         print(f"{func.__name__} took {time.perf_counter() - start:.4f} s")
...         return result
...     return wrapper
...
>>> @timer
... def add(a, b):
...     """Add two numbers."""
...     return a + b
...
>>> add.__name__
'add'
>>> add.__doc__
'Add two numbers.'
>>> add.__wrapped__(2, 3)
5
```

## A decorator with arguments

```python
>>> def repeat(times):
...     def decorator(func):
...         def wrapper(*args, **kwargs):
...             for _ in range(times):
...                 result = func(*args, **kwargs)
...             return result
...         return wrapper
...     return decorator
...
>>> @repeat(3)
... def hello(name):
...     print("hello", name)
...
>>> hello("ali")
hello ali
hello ali
hello ali
```

## lru_cache: counting the calls

```python
>>> calls = 0
>>> def fib(n):
...     global calls
...     calls += 1
...     if n < 2:
...         return n
...     return fib(n - 1) + fib(n - 2)
...
>>> fib(30)
832040
>>> calls
2692537
>>> from functools import lru_cache
>>> @lru_cache(maxsize=None)
... def fib(n):
...     global calls
...     calls += 1
...     if n < 2:
...         return n
...     return fib(n - 1) + fib(n - 2)
...
>>> calls = 0
>>> fib(30)
832040
>>> calls
31
>>> fib.cache_info()
CacheInfo(hits=28, misses=31, maxsize=None, currsize=31)
```

## functools.partial

```python
>>> from functools import partial
>>> int("1010", base=2)
10
>>> from_binary = partial(int, base=2)
>>> from_binary("1010")
10
>>> from_binary("11111111")
255
>>> def power(base, exp):
...     return base ** exp
...
>>> square = partial(power, exp=2)
>>> cube = partial(power, exp=3)
>>> square(7), cube(3)
(49, 27)
```

## retry when the server never answers

```python
>>> from retry import retry
>>> @retry(times=3, delay=0.1)
... def always_down():
...     raise ConnectionError("no route to host")
...
>>> always_down()
attempt 1 failed: no route to host
attempt 2 failed: no route to host
attempt 3 failed: no route to host
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/khan/projects/decorators/retry.py", line 12, in wrapper
    return func(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^
  File "<stdin>", line 3, in always_down
ConnectionError: no route to host
```
