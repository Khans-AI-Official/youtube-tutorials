# Lecture 8: Errors, exceptions and logging

Advanced Programming in Python, Khan's AI. Code from the video, tested with Python 3.12.

| File | What it shows |
|---|---|
| `make_dirty.py` | copies `adult.data` and breaks 40 rows in five ways (fixed seed, same rows every time) |
| `naive.py` | an importer with no error handling: it crashes on the first bad row |
| `importer.py` | a robust importer: `BadRowError`, `raise ... from`, a console and a file log handler, and a summary |
| `repl_sessions.md` | the REPL and terminal sessions from the video, with their real output |

No packages to install.

## Data

Download `adult.data` from the UCI Machine Learning Repository, Adult (Census Income) dataset:
https://archive.ics.uci.edu/dataset/2/adult

Put it in a `data` folder next to the code, so the path is `data/adult.data`.

## Run

```
python make_dirty.py      # writes data/adult_dirty.data
python naive.py           # crashes on line 656
python importer.py        # imports, skips and logs the bad rows, writes import.log
python importer.py data/adult_2027.data   # a missing file: logs an ERROR, then raises
```

Results from the video:

```
done: 32521 rows imported, 40 skipped
   16 x expected 15 columns
    8 x not a number
    8 x workclass is empty
    8 x hours_per_week out of range
```
