# Lecture 3: Data structures and their real cost

Advanced Programming in Python, Khan's AI. Code from the video, tested with Python 3.12.

| File | What it shows |
|---|---|
| `membership.py` | `x in list` vs `x in set` at 1,000 to 1,000,000 items, timed with `timeit` |
| `defaults_bug.py` | the mutable default argument bug: `bag=[]` is shared between calls |
| `defaults_fixed.py` | the fix: `bag=None`, then a new list inside the function |
| `deque_vs_list.py` | 100,000 inserts at the front: `list.insert(0, x)` vs `deque.appendleft(x)` |
| `wordfreq.py` | Project: count every word of *Pride and Prejudice* with a list, a dict and `Counter` |
| `repl_sessions.md` | the REPL sessions from the video, with their real output |

Run any file with `python <file>.py`. No packages to install.

## The book for `wordfreq.py`

`wordfreq.py` reads `data/pride_and_prejudice.txt`, the Project Gutenberg text of *Pride and Prejudice* (ebook 1342, public domain).
The copy used in the video is the GITenberg mirror of that file (724,725 bytes):

```
mkdir -p data
curl -L -o data/pride_and_prejudice.txt https://raw.githubusercontent.com/GITenberg/Pride-and-Prejudice_1342/master/1342-0.txt
```

Your timings will differ from the video (they depend on your computer); the counts will be the same.
