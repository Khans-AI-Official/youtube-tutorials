# REPL sessions from Lecture 8

Typed into the Python 3.12 REPL or the terminal. Output is copied from the real run.

## try, except, else, finally

```python
>>> int("39")
39
>>> int("abc")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: invalid literal for int() with base 10: 'abc'
>>> try:
...     age = int("abc")
... except ValueError as err:
...     print("bad age:", err)
...
bad age: invalid literal for int() with base 10: 'abc'
>>> def parse_age(text):
...     try:
...         age = int(text)
...     except ValueError:
...         print("except: not a number")
...         return None
...     else:
...         print("else: it worked")
...         return age
...     finally:
...         print("finally: always runs")
...
>>> parse_age("39")
else: it worked
finally: always runs
39
>>> parse_age("abc")
except: not a number
finally: always runs
```

## The exception hierarchy

```python
>>> ZeroDivisionError.__mro__
(<class 'ZeroDivisionError'>, <class 'ArithmeticError'>, <class 'Exception'>, <class 'BaseException'>, <class 'object'>)
>>> try:
...     1 / 0
... except ArithmeticError as err:
...     print(type(err).__name__, "caught as ArithmeticError")
...
ZeroDivisionError caught as ArithmeticError
>>> issubclass(FileNotFoundError, OSError)
True
>>> try:
...     open("missing.csv")
... except OSError as err:
...     print(type(err).__name__, "caught as OSError")
...
FileNotFoundError caught as OSError
>>> issubclass(KeyboardInterrupt, Exception)
False
```

## raise and re-raise

```python
>>> def check_hours(h):
...     if not 1 <= h <= 99:
...         raise ValueError(f"hours out of range: {h}")
...     return h
...
>>> check_hours(40)
40
>>> check_hours(-5)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<stdin>", line 3, in check_hours
ValueError: hours out of range: -5
>>> try:
...     check_hours(200)
... except ValueError:
...     print("noted, passing it on")
...     raise
...
noted, passing it on
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
  File "<stdin>", line 3, in check_hours
ValueError: hours out of range: 200
>>> def load_age(text):
...     try:
...         return int(text)
...     except ValueError as err:
...         raise RuntimeError("could not load row") from err
...
>>> load_age("abc")
Traceback (most recent call last):
  File "<stdin>", line 3, in load_age
ValueError: invalid literal for int() with base 10: 'abc'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<stdin>", line 5, in load_age
RuntimeError: could not load row
```

## Custom exceptions

```python
>>> from importer import BadRowError
>>> err = BadRowError(17, "workclass is empty")
>>> str(err)
'line 17: workclass is empty'
>>> err.line_no, err.reason
(17, 'workclass is empty')
>>> isinstance(err, Exception)
True
>>> raise err
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
importer.BadRowError: line 17: workclass is empty
```

## EAFP vs LBYL

```python
>>> ages = {"ali": 39}
>>> if "omar" in ages:
...     print(ages["omar"])
... else:
...     print("no age")
...
no age
>>> try:
...     print(ages["omar"])
... except KeyError:
...     print("no age")
...
no age
>>> ages.get("omar", "no age")
'no age'
```

## logging

```python
>>> import logging
>>> logging.warning("disk almost full")
WARNING:root:disk almost full
>>> logging.info("starting import")
>>> logging.basicConfig(level=logging.DEBUG)
>>> logging.info("starting import")
>>> logging.basicConfig(level=logging.DEBUG, format="%(levelname)s %(name)s: %(message)s", force=True)
>>> logging.info("starting import")
INFO root: starting import
>>> log = logging.getLogger("importer")
>>> log.debug("line 17: blank, skipped")
DEBUG importer: line 17: blank, skipped
>>> log.warning("skipped line 18: workclass is empty")
WARNING importer: skipped line 18: workclass is empty
>>> log.error("file not found: adult.data")
ERROR importer: file not found: adult.data
```

## Making the dirty file

```text
$ python3 make_dirty.py
wrote data/adult_dirty.data: 32,562 lines, 40 broken on purpose
```

## Three broken rows

```text
$ sed -n "656p;993p;1435p" data/adult_dirty.data
29; State-gov; 71592; Some-college; 10; Never-married; Adm-clerical; Unmarried; Asian-Pac-Islander; Female; 0; 0; 40; Philippines; <=50K
50, Self-emp-not-inc, 124793, HS-grad, 9, Married-civ-spouse, Craft-repair, Husband, White
abc, State-gov, 211115, Some-college, 10, Never-married, Protective-serv, Not-in-family, Black, Male, 0, 0, 40, United-States, <=50K
```

## naive.py

```text
$ python3 naive.py
Traceback (most recent call last):
  File "/home/khan/projects/importer/naive.py", line 7, in <module>
    rows.append({"age": int(values[0]), "hours": int(values[12])})
                        ^^^^^^^^^^^^^^
ValueError: invalid literal for int() with base 10: '29; State-gov; 71592; Some-college; 10; Never-married; Adm-clerical; Unmarried; Asian-Pac-Islander; Female; 0; 0; 40; Philippines; <=50K'
```

## importer.py

```text
$ python3 importer.py
23:11:06 INFO    importer: importing data/adult_dirty.data
23:11:06 WARNING importer: skipped line 656: expected 15 columns, got 1
23:11:06 WARNING importer: skipped line 993: expected 15 columns, got 9
23:11:06 WARNING importer: skipped line 1435: not a number (invalid literal for int() with base 10: 'abc')
23:11:06 WARNING importer: skipped line 2792: workclass is empty
23:11:06 WARNING importer: skipped line 2935: hours_per_week out of range: -5
23:11:06 WARNING importer: skipped line 4140: expected 15 columns, got 1
23:11:06 WARNING importer: skipped line 4485: expected 15 columns, got 9
23:11:06 WARNING importer: skipped line 6300: not a number (invalid literal for int() with base 10: 'abc')
23:11:06 WARNING importer: skipped line 6329: workclass is empty
23:11:06 WARNING importer: skipped line 6862: hours_per_week out of range: -5
23:11:06 WARNING importer: skipped line 7429: expected 15 columns, got 1
23:11:06 WARNING importer: skipped line 7674: expected 15 columns, got 9
23:11:06 WARNING importer: skipped line 8109: not a number (invalid literal for int() with base 10: 'abc')
23:11:06 WARNING importer: skipped line 8742: workclass is empty
23:11:06 WARNING importer: skipped line 12138: hours_per_week out of range: -5
23:11:06 WARNING importer: skipped line 12301: expected 15 columns, got 1
23:11:06 WARNING importer: skipped line 12422: expected 15 columns, got 9
23:11:06 WARNING importer: skipped line 12796: not a number (invalid literal for int() with base 10: 'abc')
23:11:06 WARNING importer: skipped line 13131: workclass is empty
23:11:06 WARNING importer: skipped line 13196: hours_per_week out of range: -5
23:11:06 WARNING importer: skipped line 13359: expected 15 columns, got 1
23:11:06 WARNING importer: skipped line 14849: expected 15 columns, got 9
23:11:06 WARNING importer: skipped line 15045: not a number (invalid literal for int() with base 10: 'abc')
23:11:06 WARNING importer: skipped line 15543: workclass is empty
23:11:06 WARNING importer: skipped line 15896: hours_per_week out of range: -5
23:11:06 WARNING importer: skipped line 15972: expected 15 columns, got 1
23:11:06 WARNING importer: skipped line 16220: expected 15 columns, got 9
23:11:06 WARNING importer: skipped line 16593: not a number (invalid literal for int() with base 10: 'abc')
23:11:06 WARNING importer: skipped line 17046: workclass is empty
23:11:06 WARNING importer: skipped line 18781: hours_per_week out of range: -5
23:11:06 WARNING importer: skipped line 21033: expected 15 columns, got 1
23:11:06 WARNING importer: skipped line 22976: expected 15 columns, got 9
23:11:06 WARNING importer: skipped line 23096: not a number (invalid literal for int() with base 10: 'abc')
23:11:06 WARNING importer: skipped line 24872: workclass is empty
23:11:06 WARNING importer: skipped line 26584: hours_per_week out of range: -5
23:11:06 WARNING importer: skipped line 27215: expected 15 columns, got 1
23:11:06 WARNING importer: skipped line 29405: expected 15 columns, got 9
23:11:06 WARNING importer: skipped line 29559: not a number (invalid literal for int() with base 10: 'abc')
23:11:06 WARNING importer: skipped line 29857: workclass is empty
23:11:06 WARNING importer: skipped line 31533: hours_per_week out of range: -5
23:11:06 INFO    importer: done: 32521 rows imported, 40 skipped
23:11:06 INFO    importer:    16 x expected 15 columns
23:11:06 INFO    importer:     8 x not a number
23:11:06 INFO    importer:     8 x workclass is empty
23:11:06 INFO    importer:     8 x hours_per_week out of range
```

## The log file

```text
$ grep -c WARNING import.log; grep DEBUG import.log
40
23:11:06 DEBUG   importer: line 32562: blank, skipped
```

## A missing file

```text
$ python3 importer.py data/adult_2027.data
23:11:07 INFO    importer: importing data/adult_2027.data
23:11:07 ERROR   importer: file not found: data/adult_2027.data
Traceback (most recent call last):
  File "/home/khan/projects/importer/importer.py", line 73, in <module>
    rows = import_file(sys.argv[1] if len(sys.argv) > 1 else "data/adult_dirty.data")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/khan/projects/importer/importer.py", line 51, in import_file
    f = open(path, newline="")
        ^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'data/adult_2027.data'
```

## import.log after that run

```text
$ cat import.log
23:11:07 INFO    importer: importing data/adult_2027.data
23:11:07 ERROR   importer: file not found: data/adult_2027.data
```
