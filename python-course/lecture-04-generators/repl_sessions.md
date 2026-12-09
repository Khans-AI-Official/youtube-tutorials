# REPL sessions from Lecture 4

Typed into the Python 3.12 REPL. Output is copied from the real run.

## Comprehensions

```python
>>> squares = []
>>> for n in range(6):
...     squares.append(n * n)
... 
>>> squares
[0, 1, 4, 9, 16, 25]
>>> [n * n for n in range(6)]
[0, 1, 4, 9, 16, 25]
>>> [n for n in range(20) if n % 3 == 0]
[0, 3, 6, 9, 12, 15, 18]
>>> words = ["darcy", "ball", "bingley", "letter"]
>>> {w: len(w) for w in words}
{'darcy': 5, 'ball': 4, 'bingley': 7, 'letter': 6}
>>> {w[0] for w in words}
{'b', 'l', 'd'}
>>> grid = [[1, 2], [3, 4], [5, 6]]
>>> [x for row in grid for x in row]
[1, 2, 3, 4, 5, 6]
```

## iter() and next()

```python
>>> nums = [10, 20, 30]
>>> it = iter(nums)
>>> next(it)
10
>>> next(it)
20
>>> next(it)
30
>>> next(it)
Traceback (most recent call last):
  File "<console>", line 1, in <module>
StopIteration
```

## An iterator class

```python
>>> class Countdown:
...     def __init__(self, start):
...         self.n = start
...     def __iter__(self):
...         return self
...     def __next__(self):
...         if self.n == 0:
...             raise StopIteration
...         self.n -= 1
...         return self.n + 1
... 
>>> list(Countdown(3))
[3, 2, 1]
>>> for n in Countdown(3):
...     print(n, end=" ")
... 
3 2 1 
```

## A generator function

```python
>>> def countdown(n):
...     while n > 0:
...         yield n
...         n -= 1
... 
>>> g = countdown(3)
>>> type(g).__name__
'generator'
>>> next(g)
3
>>> next(g)
2
>>> list(g)
[1]
>>> list(g)
[]
```

## Watching a generator pause

```python
>>> def steps():
...     print("  start")
...     yield 1
...     print("  resumed")
...     yield 2
... 
>>> g = steps()
>>> next(g)
  start
1
>>> next(g)
  resumed
2
```

## Generator expressions and memory

```python
>>> import sys
>>> big_list = [n * n for n in range(1_000_000)]
>>> big_gen = (n * n for n in range(1_000_000))
>>> sys.getsizeof(big_list)
8448728
>>> sys.getsizeof(big_gen)
200
>>> sum(big_gen)
333332833333500000
>>> sum(big_gen)
0
```

## itertools

```python
>>> from itertools import chain, islice, groupby, product, count
>>> list(chain([1, 2], [3], [4, 5]))
[1, 2, 3, 4, 5]
>>> list(islice(count(100, 5), 4))
[100, 105, 110, 115]
>>> codes = sorted([404, 200, 404, 500, 200, 200])
>>> for code, group in groupby(codes):
...     print(code, len(list(group)))
... 
200 3
404 2
500 1
>>> list(product("AB", [1, 2]))
[('A', 1), ('A', 2), ('B', 1), ('B', 2)]
>>> log = open("data/access_log_Jul95", encoding="latin-1")
>>> for line in islice(log, 2):
...     print(line.rstrip())
... 
199.72.81.55 - - [01/Jul/1995:00:00:01 -0400] "GET /history/apollo/ HTTP/1.0" 200 6245
unicomp6.unicomp.net - - [01/Jul/1995:00:00:06 -0400] "GET /shuttle/countdown/ HTTP/1.0" 200 3985
```
