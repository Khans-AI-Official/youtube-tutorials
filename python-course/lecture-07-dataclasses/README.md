# Lecture 7: Dataclasses, enums and type hints

Advanced Programming in Python, Khan's AI. Code from the video, tested with Python 3.12.

| File | What it shows |
|---|---|
| `census.py` | `Income` and `WorkClass` enums, and a frozen, ordered `Person` dataclass with a property |
| `validate.py` | a Pydantic `Row` model that checks every line of the census file and reports each bad row with its reason |
| `typed_bug.py` | two bugs that `mypy` finds without running the code (one only with `--strict`) |
| `repl_sessions.md` | the REPL and terminal sessions from the video, with their real output |

## Setup

```
pip install pydantic mypy
```

Download the data: `adult.data` from the UCI Machine Learning Repository, Adult (Census Income) dataset:
https://archive.ics.uci.edu/dataset/2/adult

Put it in a `data` folder next to the code, so the path is `data/adult.data` (32,561 rows, 3,974,305 bytes).

## Run

```
python validate.py
mypy --strict census.py validate.py
mypy typed_bug.py
```

Results from the video:

| | |
|---|---|
| good rows | 30,718 |
| bad rows | 1,843 (1,836 missing workclass, 7 missing occupation) |
| earning >50K | 7,650 of 30,718 (24.9%) |

`validate.py` also writes `bad_rows.txt`, one bad row per line with its reason.
