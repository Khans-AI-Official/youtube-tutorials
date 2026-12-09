# REPL sessions from Lecture 3

Typed into the Python 3.12 REPL. Output is copied from the real run.

## The four containers

```python
>>> scores = [72, 85, 85, 90]
>>> scores.append(64)
>>> scores
[72, 85, 85, 90, 64]
>>> point = (3, 4)
>>> point[0] = 5
Traceback (most recent call last):
  File "<console>", line 1, in <module>
TypeError: 'tuple' object does not support item assignment
>>> ids = {3, 1, 3, 2, 1}
>>> ids
{1, 2, 3}
>>> ages = {"Ali": 31, "Omar": 27}
>>> ages["Omar"]
27
```

## Hashable keys

```python
>>> seen = {}
>>> seen[(1, 2)] = "ok"
>>> seen[[1, 2]] = "no"
Traceback (most recent call last):
  File "<console>", line 1, in <module>
TypeError: unhashable type: 'list'
```

## Inspecting the default argument

```python
>>> def add_item(item, bag=[]):
...     bag.append(item)
...     return bag
... 
>>> add_item("apple")
['apple']
>>> add_item("bread")
['apple', 'bread']
>>> add_item.__defaults__
(['apple', 'bread'],)
```

## Assignment, shallow copy, deep copy

```python
>>> import copy
>>> grid = [[0, 0], [0, 0]]
>>> alias = grid
>>> shallow = grid.copy()
>>> deep = copy.deepcopy(grid)
>>> grid[0][0] = 9
>>> alias
[[9, 0], [0, 0]]
>>> shallow
[[9, 0], [0, 0]]
>>> deep
[[0, 0], [0, 0]]
```

## Nested lists: the board bug

```python
>>> board = [[0] * 3] * 3
>>> board[0][0] = 1
>>> board
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]
>>> board = [[0] * 3 for _ in range(3)]
>>> board[0][0] = 1
>>> board
[[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

## collections

```python
>>> from collections import Counter, defaultdict, deque, namedtuple
>>> Counter("mississippi").most_common(2)
[('i', 4), ('s', 4)]
>>> by_letter = defaultdict(list)
>>> for w in ["darcy", "dance", "bingley", "ball"]:
...     by_letter[w[0]].append(w)
... 
>>> dict(by_letter)
{'d': ['darcy', 'dance'], 'b': ['bingley', 'ball']}
>>> last3 = deque(maxlen=3)
>>> for page in [1, 2, 3, 4, 5]:
...     last3.append(page)
... 
>>> last3
deque([3, 4, 5], maxlen=3)
>>> Point = namedtuple("Point", "x y")
>>> p = Point(3, 4)
>>> p.x + p.y
7
```
