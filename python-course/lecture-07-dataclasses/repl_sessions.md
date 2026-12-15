# REPL sessions from Lecture 7

Typed into the Python 3.12 REPL or the terminal. Output is copied from the real run.

## A plain class

```python
>>> class Person:
...     def __init__(self, age, education, hours):
...         self.age = age
...         self.education = education
...         self.hours = hours
...
>>> a = Person(39, "Bachelors", 40)
>>> b = Person(39, "Bachelors", 40)
>>> a
<__main__.Person object at 0x7f4fec221f40>
>>> a == b
False
```

## @dataclass

```python
>>> from dataclasses import dataclass
>>> @dataclass
... class Person:
...     age: int
...     education: str
...     hours: int
...
>>> a = Person(39, "Bachelors", 40)
>>> b = Person(39, "Bachelors", 40)
>>> a
Person(age=39, education='Bachelors', hours=40)
>>> a == b
True
>>> a.hours = 45
>>> a
Person(age=39, education='Bachelors', hours=45)
>>> Person("39", "Bachelors", 40)
Person(age='39', education='Bachelors', hours=40)
```

## Defaults and field()

```python
>>> from dataclasses import dataclass, field
>>> @dataclass
... class Person:
...     age: int
...     tags: list[str] = []
...
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib/python3.12/dataclasses.py", line 1268, in dataclass
    return wrap(cls)
           ^^^^^^^^^
  File "/usr/lib/python3.12/dataclasses.py", line 1258, in wrap
    return _process_class(cls, init, repr, eq, order, unsafe_hash,
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/dataclasses.py", line 994, in _process_class
    cls_fields.append(_get_field(cls, name, type, kw_only))
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/dataclasses.py", line 852, in _get_field
    raise ValueError(f'mutable default {type(f.default)} for field '
ValueError: mutable default <class 'list'> for field tags is not allowed: use default_factory
>>> @dataclass
... class Person:
...     age: int
...     hours: int = 40
...     tags: list[str] = field(default_factory=list)
...
>>> p = Person(25)
>>> p
Person(age=25, hours=40, tags=[])
>>> p.tags.append("student")
>>> p
Person(age=25, hours=40, tags=['student'])
>>> Person(30).tags
[]
>>> @dataclass
... class Bad:
...     hours: int = 40
...     age: int
...
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib/python3.12/dataclasses.py", line 1268, in dataclass
    return wrap(cls)
           ^^^^^^^^^
  File "/usr/lib/python3.12/dataclasses.py", line 1258, in wrap
    return _process_class(cls, init, repr, eq, order, unsafe_hash,
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/dataclasses.py", line 1063, in _process_class
    _init_fn(all_init_fields,
  File "/usr/lib/python3.12/dataclasses.py", line 585, in _init_fn
    raise TypeError(f'non-default argument {f.name!r} '
TypeError: non-default argument 'age' follows default argument
```

## frozen and order

```python
>>> from dataclasses import dataclass
>>> @dataclass(frozen=True, order=True)
... class Person:
...     age: int
...     education: str
...
>>> p = Person(39, "Bachelors")
>>> p.age = 40
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<string>", line 4, in __setattr__
dataclasses.FrozenInstanceError: cannot assign to field 'age'
>>> people = [Person(52, "HS-grad"), Person(28, "Masters"), Person(39, "Bachelors")]
>>> sorted(people)
[Person(age=28, education='Masters'), Person(age=39, education='Bachelors'), Person(age=52, education='HS-grad')]
>>> max(people)
Person(age=52, education='HS-grad')
>>> len({p, Person(39, "Bachelors")})
1
```

## Enum

```python
>>> from enum import Enum
>>> class Income(Enum):
...     LOW = "<=50K"
...     HIGH = ">50K"
...
>>> Income(">50K")
<Income.HIGH: '>50K'>
>>> Income.HIGH.name, Income.HIGH.value
('HIGH', '>50K')
>>> list(Income)
[<Income.LOW: '<=50K'>, <Income.HIGH: '>50K'>]
>>> Income(">50k")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib/python3.12/enum.py", line 757, in __call__
    return cls.__new__(cls, value)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/enum.py", line 1171, in __new__
    raise ve_exc
ValueError: '>50k' is not a valid Income
>>> Income.HIGH == ">50K"
False
>>> Income(">50K") == Income.HIGH
True
>>> Income(">50K") is Income.HIGH
True
```

## Type hints

```python
>>> def average(xs: list[float]) -> float:
...     return sum(xs) / len(xs)
...
>>> average([40, 38, 50])
42.666666666666664
>>> average.__annotations__
{'xs': list[float], 'return': <class 'float'>}
>>> average("abc")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<stdin>", line 2, in average
TypeError: unsupported operand type(s) for +: 'int' and 'str'
>>> def find_age(ages: dict[str, int], name: str) -> int | None:
...     return ages.get(name)
...
>>> ages = {"ali": 39, "bilal": 28}
>>> find_age(ages, "ali")
39
>>> print(find_age(ages, "omar"))
None
>>> from typing import Optional, Union
>>> Optional[int] == Union[int, None] == (int | None)
True
```

## TypedDict and Protocol

```python
>>> from typing import TypedDict, Protocol
>>> class RowDict(TypedDict):
...     age: int
...     income: str
...
>>> r: RowDict = {"age": 39, "income": ">50K"}
>>> type(r)
<class 'dict'>
>>> class HasHours(Protocol):
...     hours: int
...
>>> def yearly_hours(x: HasHours) -> int:
...     return x.hours * 52
...
>>> from dataclasses import dataclass
>>> @dataclass
... class Worker:
...     hours: int
...
>>> yearly_hours(Worker(40))
2080
```

## mypy

```text
$ mypy typed_bug.py
typed_bug.py:14: error: Unsupported operand types for + ("str" and "int")  [operator]
typed_bug.py:14: error: Unsupported operand types for + ("str" and "None")  [operator]
typed_bug.py:14: note: Right operand is of type "int | None"
Found 2 errors in 1 file (checked 1 source file)
```

## mypy --strict

```text
$ mypy --strict typed_bug.py
typed_bug.py:9: error: Non-overlapping equality check (left operand type: "Income", right operand type: "Literal['>50K']")  [comparison-overlap]
typed_bug.py:14: error: Unsupported operand types for + ("str" and "int")  [operator]
typed_bug.py:14: error: Unsupported operand types for + ("str" and "None")  [operator]
typed_bug.py:14: note: Right operand is of type "int | None"
Found 3 errors in 1 file (checked 1 source file)
```

## Pydantic

```python
>>> from pydantic import BaseModel, Field
>>> class Row(BaseModel):
...     age: int = Field(ge=17, le=90)
...     hours_per_week: int = Field(ge=1, le=99)
...
>>> Row(age="39", hours_per_week="40")
Row(age=39, hours_per_week=40)
>>> Row(age="abc", hours_per_week=40)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/local/lib/python3.12/dist-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
pydantic_core._pydantic_core.ValidationError: 1 validation error for Row
age
  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='abc', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_parsing
>>> Row(age=150, hours_per_week=0)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/local/lib/python3.12/dist-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
pydantic_core._pydantic_core.ValidationError: 2 validation errors for Row
age
  Input should be less than or equal to 90 [type=less_than_equal, input_value=150, input_type=int]
    For further information visit https://errors.pydantic.dev/2.14/v/less_than_equal
hours_per_week
  Input should be greater than or equal to 1 [type=greater_than_equal, input_value=0, input_type=int]
    For further information visit https://errors.pydantic.dev/2.14/v/greater_than_equal
```

## The project: first run (crashes on max)

```text
$ python3 validate.py
good rows: 30,718
bad rows:  1,843
  line 28: workclass='?' (enum)
  line 62: workclass='?' (enum)
  line 70: workclass='?' (enum)
  line 78: workclass='?' (enum)
  line 107: workclass='?' (enum)
reasons: [('workclass', 1836), ('occupation', 7)]
earning >50K: 7,650 of 30,718 (24.9%)
Traceback (most recent call last):
  File "/home/khan/projects/census/validate.py", line 50, in <module>
    print("oldest:", max(people))
                     ^^^^^^^^^^^
  File "<string>", line 4, in __gt__
TypeError: '>' not supported between instances of 'WorkClass' and 'WorkClass'
```

## The project: fixed run

```text
$ python3 validate.py
good rows: 30,718
bad rows:  1,843
  line 28: workclass='?' (enum)
  line 62: workclass='?' (enum)
  line 70: workclass='?' (enum)
  line 78: workclass='?' (enum)
  line 107: workclass='?' (enum)
reasons: [('workclass', 1836), ('occupation', 7)]
earning >50K: 7,650 of 30,718 (24.9%)
oldest: Person(age=90, workclass=<WorkClass.PRIVATE: 'Private'>, education='HS-grad', education_num=9, occupation='Other-service', hours_per_week=40, income=<Income.LOW: '<=50K'>, tags=[])
```

## bad_rows.txt

```text
$ head -3 bad_rows.txt
28	workclass='?' (enum)
62	workclass='?' (enum)
70	workclass='?' (enum)
```

## mypy --strict on the project

```text
$ mypy --strict census.py validate.py
Success: no issues found in 2 source files
```
