# Lecture 10: Context managers and resource handling

Advanced Programming in Python, Khan's AI. Code from the video, tested with Python 3.12.

| File | What it shows |
|---|---|
| `bench.py` | the project: a `@contextmanager` timer and a temporary-folder sandbox that always cleans up, used to time three CSV readers on the census file; results saved to SQLite with `closing()` and `with conn` |
| `requirements.txt` | `pandas`, used by the third reader |
| `repl_sessions.md` | the REPL and terminal sessions from the video, with their real output |

## Install

```
pip install -r requirements.txt
```

## Data

Download `adult.data` from the UCI Machine Learning Repository, Adult (Census Income) dataset:
https://archive.ics.uci.edu/dataset/2/adult

Put it in a `data` folder next to the code, so the path is `data/adult.data`.

## Run

```
python bench.py           # times csv.reader, csv.DictReader and pandas on 325,610 rows
python bench.py --fail    # crashes inside the sandbox on purpose: the sandbox is still removed
```

Results from the first run in the video (your times will differ):

```
325,610 rows, 39.7 MB
csv.reader       0.405 s
csv.DictReader   0.768 s
pandas           0.289 s
same answer from all three: True 12562570
sandbox removed: True
rows in results.db: 3
```
