# REPL sessions from Lecture 10

Typed into the Python 3.12 REPL or the terminal, in `~/projects/bench`. Output is copied from the real run. Timings depend on the machine.

## Why with exists

```python
>>> f = open("data/adult.data", encoding="utf-8")
>>> ages = [int(line.split(",")[0]) for line in f]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: invalid literal for int() with base 10: '\n'
>>> f.closed
False
>>> with open("data/adult.data", encoding="utf-8") as f:
...     ages = [int(line.split(",")[0]) for line in f]
...
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
ValueError: invalid literal for int() with base 10: '\n'
>>> f.closed
True
>>> with open("data/adult.data", encoding="utf-8") as f:
...     ages = [int(line.split(",")[0]) for line in f if line.strip()]
...
>>> f.closed, len(ages), max(ages)
(True, 32561, 90)
```

## __enter__ and __exit__

```python
>>> class Announce:
...     def __init__(self, name):
...         self.name = name
...     def __enter__(self):
...         print("enter", self.name)
...         return self
...     def __exit__(self, exc_type, exc, tb):
...         print("exit", self.name, exc_type)
...         return False
...
>>> with Announce("A") as a:
...     print("inside, a.name is", a.name)
...
enter A
inside, a.name is A
exit A None
>>> with Announce("B"):
...     1 / 0
...
enter B
exit B <class 'ZeroDivisionError'>
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
ZeroDivisionError: division by zero
```

## @contextmanager

```python
>>> from contextlib import contextmanager
>>> @contextmanager
... def announce(name):
...     print("enter", name)
...     yield name.upper()
...     print("exit", name)
...
>>> with announce("a") as value:
...     print("inside, value is", value)
...
enter a
inside, value is A
exit a
>>> with announce("b"):
...     1 / 0
...
enter b
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
ZeroDivisionError: division by zero
>>> @contextmanager
... def announce(name):
...     print("enter", name)
...     try:
...         yield name.upper()
...     finally:
...         print("exit", name)
...
>>> with announce("c"):
...     1 / 0
...
enter c
exit c
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
ZeroDivisionError: division by zero
```

## Timers, locks and sqlite3

```python
>>> import time
>>> @contextmanager
... def timer(label):
...     start = time.perf_counter()
...     try:
...         yield
...     finally:
...         print(f"{label}: {time.perf_counter() - start:.4f} s")
...
>>> with timer("sum of ages"):
...     total = sum(ages)
...
sum of ages: 0.0002 s
>>> total
1256257
>>> import threading
>>> lock = threading.Lock()
>>> with lock:
...     print("inside, locked:", lock.locked())
...
inside, locked: True
>>> lock.locked()
False
>>> import sqlite3
>>> with sqlite3.connect("people.db") as conn:
...     _ = conn.execute("CREATE TABLE IF NOT EXISTS people (name TEXT, age INTEGER)")
...     _ = conn.execute("INSERT INTO people VALUES (?, ?)", ("Ali", 39))
...
>>> conn.execute("SELECT name, age FROM people").fetchall()
[('Ali', 39)]
>>> try:
...     with conn:
...         _ = conn.execute("INSERT INTO people VALUES (?, ?)", ("Bilal", 50))
...         raise ValueError("something went wrong")
... except ValueError as err:
...     print("caught:", err)
...
caught: something went wrong
>>> conn.execute("SELECT name, age FROM people").fetchall()
[('Ali', 39)]
>>> from contextlib import closing
>>> with closing(sqlite3.connect("people.db")) as db:
...     print(db.execute("SELECT count(*) FROM people").fetchone())
...
(1,)
>>> db.execute("SELECT 1")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
sqlite3.ProgrammingError: Cannot operate on a closed database.
```

## Suppressing errors

```python
>>> class Swallow:
...     def __enter__(self):
...         return self
...     def __exit__(self, exc_type, exc, tb):
...         print("swallowed:", repr(exc))
...         return True
...
>>> with Swallow():
...     int("abc")
...     print("this line never runs")
...
swallowed: ValueError("invalid literal for int() with base 10: 'abc'")
>>> print("the program keeps going")
the program keeps going
>>> with Swallow():
...     pritn("typo")
...
swallowed: NameError("name 'pritn' is not defined")
>>> from contextlib import suppress
>>> import os
>>> with suppress(FileNotFoundError):
...     os.remove("old_report.json")
...
>>> os.remove("old_report.json")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'old_report.json'
```

## ExitStack

```python
>>> from contextlib import ExitStack
>>> with ExitStack() as stack:
...     for name in "ABC":
...         _ = stack.enter_context(Announce(name))
...     print("all three are open")
...
enter A
enter B
enter C
all three are open
exit C None
exit B None
exit A None
>>> names = ["a.txt", "b.txt", "c.txt"]
>>> with ExitStack() as stack:
...     files = [stack.enter_context(open(n, "w", encoding="utf-8")) for n in names]
...     for f in files:
...         _ = f.write("hello\n")
...     _ = stack.callback(print, "callback: runs before the files close")
...
callback: runs before the files close
>>> [f.closed for f in files]
[True, True, True]
```

## Temporary folders

```python
>>> import tempfile
>>> from pathlib import Path
>>> with tempfile.TemporaryDirectory(prefix="demo_") as tmp:
...     _ = Path(tmp, "scratch.txt").write_text("temporary", encoding="utf-8")
...     print(tmp, Path(tmp).exists())
...
/tmp/demo_uj1xpjnv True
>>> Path(tmp).exists()
False
```

## Project: bench.py

```text
$ python3 bench.py
sandbox: /tmp/bench_4yyqcto9
325,610 rows, 39.7 MB
csv.reader       0.405 s
csv.DictReader   0.768 s
pandas           0.289 s
same answer from all three: True 12562570
sandbox removed: True
rows in results.db: 3
$ python3 bench.py
sandbox: /tmp/bench_zc9nw0z8
325,610 rows, 39.7 MB
csv.reader       0.399 s
csv.DictReader   1.009 s
pandas           0.290 s
same answer from all three: True 12562570
sandbox removed: True
rows in results.db: 6
$ python3 bench.py --fail
sandbox: /tmp/bench_uhe8if8e
325,610 rows, 39.7 MB
csv.reader       0.557 s
csv.DictReader   1.212 s
pandas           0.297 s
same answer from all three: True 12562570
sandbox removed: True
Traceback (most recent call last):
  File "/home/khan/projects/bench/bench.py", line 97, in <module>
    main()
  File "/home/khan/projects/bench/bench.py", line 92, in main
    raise RuntimeError("simulated crash inside the sandbox")
RuntimeError: simulated crash inside the sandbox
$ ls /tmp | grep -c bench_
0
$ python3 -c "import sqlite3; print(sqlite3.connect('results.db').execute('SELECT reader, round(avg(seconds), 3) FROM runs GROUP BY reader ORDER BY 2').fetchall())"
[('pandas', 0.289), ('csv.reader', 0.402), ('csv.DictReader', 0.888)]
```
