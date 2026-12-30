# Lecture 9: Files, paths and data formats

Advanced Programming in Python, Khan's AI. Code from the video, tested with Python 3.12.

| File | What it shows |
|---|---|
| `make_sample.py` | creates a messy `downloads/` folder: 40 mixed files with dates in Oct, Nov and Dec 2026 (fixed seed) |
| `config.toml` | the organiser's settings: the source folder, the report file, and which suffixes go in which category |
| `organiser.py` | the project: sorts `downloads/` into `Category/YYYY-MM/`, handles name collisions, supports a dry run, writes `report.json` |
| `organise30.py` | the 30-line version from the Short (no config file, no dry run) |
| `repl_sessions.md` | the REPL and terminal sessions from the video, with their real output |

No packages to install. `tomllib` needs Python 3.11 or newer.

## Data

The REPL parts use `adult.data` from the UCI Machine Learning Repository, Adult (Census Income) dataset:
https://archive.ics.uci.edu/dataset/2/adult

Put it in a `data` folder next to the code, so the path is `data/adult.data`. The project itself needs no download: `make_sample.py` creates its own files.

## Run

```
python make_sample.py                       # creates downloads/ with 40 files
ORGANISER_DRY_RUN=1 python organiser.py     # dry run: shows what would move, moves nothing
python organiser.py                         # sorts the files and writes report.json
python organiser.py                         # second run: 0 files moved
```

Setting the dry-run variable on Windows:

```
set ORGANISER_DRY_RUN=1          (Command Prompt)
$env:ORGANISER_DRY_RUN = "1"     (PowerShell)
```

Results from the video:

```
Documents    11
Images        9
Data          6
Archives      3
Code          3
Installers    2
Video         2
Other         2
Audio         2
40 files moved, report: report.json
```

Safety note from the lecture: never `pickle.load` data you did not create. A pickle can run code while it loads.
