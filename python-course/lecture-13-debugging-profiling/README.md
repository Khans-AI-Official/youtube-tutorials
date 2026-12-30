# Lecture 13: Debugging and profiling

Advanced Programming in Python, Khan's AI. Code from the video, tested with Python 3.12.

| File | What it shows |
|---|---|
| `download_books.py` | downloads five public-domain books from Project Gutenberg into `books/` |
| `wordfreq_slow.py` | the 10 most common words in the five books: correct, but slow |
| `wordfreq.py` | the same program after the two fixes: `str.translate` and a `set` |
| `stop_words.txt` | the 335 common words that are skipped |
| `chapters.py` | words per chapter, after fixing the bug found with pdb, and with a clear error for books without "Chapter N" headings |
| `mem.py` | peak memory of two ways to count words, measured with `tracemalloc` |
| `steps/` | the versions from the video: `chapters_v1.py` (the bug), `chapters_bp.py` (with `breakpoint()`), `chapters_v2.py` (the regex fix), `wordfreq_lp.py` (with `@profile` for line_profiler), `wordfreq_fix1.py` (fix 1 only) |
| `repl_sessions.md` | every debugger, REPL and terminal session from the video, with its real output |

## Install

```
pip install -r requirements.txt
python download_books.py
```

## Run

```
python wordfreq_slow.py
python wordfreq.py
python -m cProfile -s tottime wordfreq_slow.py
python -m cProfile -o slow.prof wordfreq_slow.py
snakeviz slow.prof
python mem.py --where
```

The files in `steps/` import from `wordfreq.py`, so copy one to the main folder before you run it, for example:

```
cp steps/chapters_v1.py chapters.py      # the buggy version
python -m pdb chapters.py books/frankenstein.txt
cp steps/wordfreq_lp.py .
kernprof -l -v wordfreq_lp.py
```

`git checkout chapters.py` (or a fresh download of this folder) brings back the fixed version.

From the video (best of three runs each):

```
wordfreq_slow.py   took 1.52 s
wordfreq.py        took 0.34 s   (same output)
```

The books come from Project Gutenberg, https://www.gutenberg.org. They are not stored in this repository.
