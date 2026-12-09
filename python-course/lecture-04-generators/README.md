# Lecture 4: Comprehensions, iterators and generators

Advanced Programming in Python, Khan's AI. Code from the video, tested with Python 3.12.

| File | What it shows |
|---|---|
| `logparse.py` | `parse_line()`: one log line to a small dict, or `None` if the line is broken |
| `load_all.py` | the obvious way: read the whole log into lists, measure peak memory with `tracemalloc` |
| `log_pipeline.py` | the generator pipeline: `read_lines` -> `parse` -> `only_errors` -> `Counter`, errors per hour |
| `repl_sessions.md` | the REPL sessions from the video, with their real output |

Run with `python load_all.py` and `python log_pipeline.py`. No packages to install.

## The data

The scripts read `data/access_log_Jul95`: every HTTP request to the NASA Kennedy Space Center web server in July 1995
(1,891,714 lines, 205,242,368 bytes). It is published by the Internet Traffic Archive:
https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html

Download `NASA_access_log_Jul95.gz`, then:

```
mkdir -p data
gunzip -c NASA_access_log_Jul95.gz > data/access_log_Jul95
```

The `.gz` used in the video has MD5 `b7e1447e521cdb602f51e78a170db542`.

Results from the video (your times will differ, the counts will not):

| | errors found | time | peak memory |
|---|---|---|---|
| `load_all.py` | 10,980 | 16.8 s | 667 MB |
| `log_pipeline.py` | 10,980 | 13.2 s | 0.05 MB |
