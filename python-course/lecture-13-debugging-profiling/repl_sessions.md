# Sessions from Lecture 13

Run in `~/projects/wordfreq` with Python 3.12 on 30 December 2026. Output is copied from the real run. Timings will differ on your machine.

Some steps copy a file from `steps/` over `chapters.py` first (for example `cp steps/chapters_v1.py chapters.py`); those copy commands are not shown.

## Debugging chapters.py

```console
$ python chapters.py books/frankenstein.txt
48 chapters
words per chapter: shortest 1, longest 8,238
```

## pdb

```console
$ python -m pdb chapters.py books/frankenstein.txt
> /home/khan/projects/wordfreq/chapters.py(1)<module>()
-> """How long is each chapter of a book, in words?"""
(Pdb) l 8,14
  8  	def chapter_lengths(text):
  9  	    pieces = text.split("Chapter")
 10  	    lengths = []
 11  	    for piece in pieces[1:]:
 12  	        words = piece.split()
 13  	        lengths.append(len(words))
 14  	    return lengths
(Pdb) b 12
Breakpoint 1 at /home/khan/projects/wordfreq/chapters.py:12
(Pdb) c
> /home/khan/projects/wordfreq/chapters.py(12)chapter_lengths()
-> words = piece.split()
(Pdb) p len(pieces)
49
(Pdb) p piece
' 1\n '
(Pdb) n
> /home/khan/projects/wordfreq/chapters.py(13)chapter_lengths()
-> lengths.append(len(words))
(Pdb) p words
['1']
(Pdb) display len(lengths)
display len(lengths): 0
(Pdb) c
> /home/khan/projects/wordfreq/chapters.py(12)chapter_lengths()
-> words = piece.split()
display len(lengths): 1  [old: 0]
(Pdb) c
> /home/khan/projects/wordfreq/chapters.py(12)chapter_lengths()
-> words = piece.split()
display len(lengths): 2  [old: 1]
(Pdb) p piece
' 3\n '
(Pdb) w
  /usr/lib/python3.12/bdb.py(600)run()
-> exec(cmd, globals, locals)
  <string>(1)<module>()
  /home/khan/projects/wordfreq/chapters.py(25)<module>()
-> main(sys.argv[1])
  /home/khan/projects/wordfreq/chapters.py(19)main()
-> lengths = chapter_lengths(text)
> /home/khan/projects/wordfreq/chapters.py(12)chapter_lengths()
-> words = piece.split()
(Pdb) cl 1
Deleted breakpoint 1 at /home/khan/projects/wordfreq/chapters.py:12
(Pdb) c
48 chapters
words per chapter: shortest 1, longest 8,238
The program finished and will be restarted
> /home/khan/projects/wordfreq/chapters.py(1)<module>()
-> """How long is each chapter of a book, in words?"""
(Pdb) q
```

## breakpoint()

```console
$ python chapters.py books/frankenstein.txt
> /home/khan/projects/wordfreq/chapters.py(15)chapter_lengths()
-> lengths.append(len(words))
(Pdb) p len(words), words
(1, ['1'])
(Pdb) ll
  8  	def chapter_lengths(text):
  9  	    pieces = text.split("Chapter")
 10  	    lengths = []
 11  	    for piece in pieces[1:]:
 12  	        words = piece.split()
 13  	        if len(words) < 50:
 14  	            breakpoint()
 15  ->	        lengths.append(len(words))
 16  	    return lengths
(Pdb) c
> /home/khan/projects/wordfreq/chapters.py(15)chapter_lengths()
-> lengths.append(len(words))
(Pdb) p words
['2']
(Pdb) q
Traceback (most recent call last):
  File "/home/khan/projects/wordfreq/chapters.py", line 27, in <module>
    main(sys.argv[1])
  File "/home/khan/projects/wordfreq/chapters.py", line 21, in main
    lengths = chapter_lengths(text)
              ^^^^^^^^^^^^^^^^^^^^^
  File "/home/khan/projects/wordfreq/chapters.py", line 15, in chapter_lengths
    lengths.append(len(words))
    ^^^^^^^
  File "/usr/lib/python3.12/bdb.py", line 90, in trace_dispatch
    return self.dispatch_line(frame)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/bdb.py", line 115, in dispatch_line
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
```

```console
$ PYTHONBREAKPOINT=0 python chapters.py books/frankenstein.txt
48 chapters
words per chapter: shortest 1, longest 8,238
```

## The fix

```console
$ grep -n -w "Chapter 1" books/frankenstein.txt
43: Chapter 1
652:Chapter 1
$ python chapters.py books/frankenstein.txt
24 chapters
words per chapter: shortest 1,764, longest 8,237
```

## Post-mortem debugging

```console
$ python chapters.py books/sherlock_holmes.txt
0 chapters
Traceback (most recent call last):
  File "/home/khan/projects/wordfreq/chapters.py", line 26, in <module>
    main(sys.argv[1])
  File "/home/khan/projects/wordfreq/chapters.py", line 22, in main
    print(f"words per chapter: shortest {min(lengths):,}, longest {max(lengths):,}")
                                         ^^^^^^^^^^^^
ValueError: min() iterable argument is empty
$ python -m pdb -c continue chapters.py books/sherlock_holmes.txt
0 chapters
Traceback (most recent call last):
  File "/usr/lib/python3.12/pdb.py", line 1944, in main
    pdb._run(target)
  File "/usr/lib/python3.12/pdb.py", line 1738, in _run
    self.run(target.code)
  File "/usr/lib/python3.12/bdb.py", line 600, in run
    exec(cmd, globals, locals)
  File "<string>", line 1, in <module>
  File "/home/khan/projects/wordfreq/chapters.py", line 26, in <module>
    main(sys.argv[1])
  File "/home/khan/projects/wordfreq/chapters.py", line 22, in main
    print(f"words per chapter: shortest {min(lengths):,}, longest {max(lengths):,}")
                                         ^^^^^^^^^^^^
ValueError: min() iterable argument is empty
Uncaught exception. Entering post mortem debugging
Running 'cont' or 'step' will restart the program
> /home/khan/projects/wordfreq/chapters.py(22)main()
-> print(f"words per chapter: shortest {min(lengths):,}, longest {max(lengths):,}")
(Pdb) p lengths
[]
(Pdb) p len(text)
562213
(Pdb) p text[:200]
'\n\n\n\nThe Adventures of Sherlock Holmes\n\nby Arthur Conan Doyle\n\n\nContents\n\n   I.     A Scandal in Bohemia\n   II.    The Red-Headed League\n   III.   A Case of Identity\n   IV.    The Boscombe Valley Myste'
(Pdb) q
Post mortem debugger finished. The /home/khan/projects/wordfreq/chapters.py will be restarted
> /home/khan/projects/wordfreq/chapters.py(1)<module>()
-> """How long is each chapter of a book, in words?"""
(Pdb) q
$ python chapters.py books/sherlock_holmes.txt
books/sherlock_holmes.txt: no 'Chapter N' headings found
```

## Common bug patterns (REPL)

```python
>>> funcs = [lambda: i for i in range(3)]
>>> [f() for f in funcs]
[2, 2, 2]
>>> funcs = [lambda i=i: i for i in range(3)]
>>> [f() for f in funcs]
[0, 1, 2]
>>> words = ["the", "the", "whale", "the"]
>>> for w in words:
...     if w == "the":
...         words.remove(w)
...
>>> words
['whale', 'the']
>>> words = ["the", "the", "whale", "the"]
>>> [w for w in words if w != "the"]
['whale']
>>> list = ["whale", "sea"]
>>> list("abc")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'list' object is not callable
>>> del list
>>> list("abc")
['a', 'b', 'c']
>>> ranked = [5, 3, 9].sort()
>>> print(ranked)
None
>>> sorted([5, 3, 9])
[3, 5, 9]
```

## Profiling wordfreq_slow.py

```console
$ python download_books.py
books/pride_and_prejudice.txt  772,479 bytes
books/moby_dick.txt  1,276,315 bytes
books/frankenstein.txt  448,885 bytes
books/sherlock_holmes.txt  607,606 bytes
books/tale_of_two_cities.txt  807,197 bytes
$ wc -w books/*.txt
  78106 books/frankenstein.txt
 215845 books/moby_dick.txt
 130426 books/pride_and_prejudice.txt
 107558 books/sherlock_holmes.txt
 138934 books/tale_of_two_cities.txt
 670869 total
$ python wordfreq_slow.py
frankenstein          29,797 words kept
moby_dick             91,877 words kept
pride_and_prejudice   46,507 words kept
sherlock_holmes       37,341 words kept
tale_of_two_cities    52,940 words kept
  mr          1,771
  man         1,281
  little      1,033
  time        1,031
  whale         962
  know          835
  long          758
  old           758
  good          722
  great         722
took 1.56 s
$ python -m cProfile -s tottime wordfreq_slow.py | grep -A 14 'function calls'
         25914363 function calls (25914281 primitive calls) in 5.760 seconds

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
   655590    2.417    0.000    4.526    0.000 wordfreq_slow.py:16(clean_word)
 24256834    2.032    0.000    2.032    0.000 {method 'replace' of 'str' objects}
        5    1.091    0.218    5.711    1.142 wordfreq_slow.py:23(count_words)
   310553    0.082    0.000    0.082    0.000 {method 'get' of 'dict' objects}
   655590    0.077    0.000    0.077    0.000 {method 'lower' of 'str' objects}
      129    0.022    0.000    0.022    0.000 {method 'split' of 'str' objects}
        1    0.009    0.009    5.754    5.754 wordfreq_slow.py:36(main)
        2    0.007    0.003    0.012    0.006 {built-in method builtins.sorted}
        6    0.005    0.001    0.008    0.001 {method 'read' of '_io.TextIOWrapper' objects}
    29207    0.005    0.000    0.005    0.000 wordfreq_slow.py:33(<lambda>)
$ python -m cProfile -o slow.prof wordfreq_slow.py > /dev/null
$ timeout 4 snakeviz -s -p 8080 slow.prof
snakeviz web server started on 127.0.0.1:8080; enter Ctrl-C to exit
http://127.0.0.1:8080/snakeviz/%2Fhome%2Fkhan%2Fprojects%2Fwordfreq%2Fslow.prof
$ kernprof -l -v wordfreq_lp.py | tail -n 17
Timer unit: 1e-06 s

Total time: 8.29377 s
File: wordfreq_lp.py
Function: count_words at line 23

Line #      Hits         Time  Per Hit   % Time  Line Contents
==============================================================
    23                                           @profile
    24                                           def count_words(text):
    25         5         10.2      2.0      0.0      counts = {}
    26    655595     149597.4      0.2      1.8      for raw in text.split():
    27    655590    6923191.2     10.6     83.5          word = clean_word(raw)
    28    655590    1093435.5      1.7     13.2          if word and word not in STOP_WORDS:
    29    258462     127519.7      0.5      1.5              counts[word] = counts.get(word, 0) + 1
    30         5         12.6      2.5      0.0      return counts
$ diff wordfreq_slow.py wordfreq.py
1c1
< """The 10 most common words in five books. Correct, but slow."""
---
> """The 10 most common words in five books. Same answer, two fixes."""
6c6,7
< STOP_WORDS = Path("stop_words.txt").read_text(encoding="utf-8").split()
---
> DELETE_PUNCTUATION = str.maketrans("", "", PUNCTUATION)
> STOP_WORDS = set(Path("stop_words.txt").read_text(encoding="utf-8").split())
17,20c18
<     word = word.lower()
<     for ch in PUNCTUATION:
<         word = word.replace(ch, "")
<     return word
---
>     return word.lower().translate(DELETE_PUNCTUATION)
$ python wordfreq.py
frankenstein          29,797 words kept
moby_dick             91,877 words kept
pride_and_prejudice   46,507 words kept
sherlock_holmes       37,341 words kept
tale_of_two_cities    52,940 words kept
  mr          1,771
  man         1,281
  little      1,033
  time        1,031
  whale         962
  know          835
  long          758
  old           758
  good          722
  great         722
took 0.34 s
$ diff <(python wordfreq_slow.py | head -n -1) <(python wordfreq.py | head -n -1) && echo "same output"
same output
$ for i in 1 2 3; do python wordfreq_slow.py | tail -n 1; done
took 1.52 s
took 2.69 s
took 1.74 s
$ for i in 1 2 3; do python wordfreq_fix1.py | tail -n 1; done
took 1.15 s
took 1.20 s
took 1.16 s
$ for i in 1 2 3; do python wordfreq.py | tail -n 1; done
took 0.34 s
took 0.34 s
took 0.35 s
$ python -m cProfile -s tottime wordfreq.py | grep -A 10 'function calls'
         2313124 function calls (2313042 primitive calls) in 0.804 seconds

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
   655595    0.294    0.000    0.294    0.000 {method 'translate' of 'str' objects}
   655590    0.174    0.000    0.540    0.000 wordfreq.py:17(clean_word)
        5    0.158    0.032    0.760    0.152 wordfreq.py:21(count_words)
   655590    0.072    0.000    0.072    0.000 {method 'lower' of 'str' objects}
   310553    0.049    0.000    0.049    0.000 {method 'get' of 'dict' objects}
      129    0.023    0.000    0.023    0.000 {method 'split' of 'str' objects}
$ python mem.py --where
    /home/khan/projects/wordfreq/mem.py:12: size=35.4 MiB, count=670871, average=55 B
    /usr/lib/python3.12/pathlib.py:1030: size=7391 KiB, count=5, average=1478 KiB
    /usr/lib/python3.12/pathlib.py:1015: size=295 B, count=5, average=59 B
all_at_once   670,869 words, peak 52.1 MB
line_by_line  670,869 words, peak 5.2 MB
```

`kernprof` ran a copy of `steps/wordfreq_lp.py`, and the fix-1 timings ran a copy of `steps/wordfreq_fix1.py`.
