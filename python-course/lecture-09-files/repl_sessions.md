# REPL sessions from Lecture 9

Typed into the Python 3.12 REPL or the terminal, in `~/projects/files`. Output is copied from the real run.

## pathlib

```python
>>> from pathlib import Path, PureWindowsPath
>>> Path.home()
PosixPath('/home/khan')
>>> p = Path("data") / "adult.data"
>>> p
PosixPath('data/adult.data')
>>> p.name, p.stem, p.suffix
('adult.data', 'adult', '.data')
>>> p.parent
PosixPath('data')
>>> p.exists(), p.is_file()
(True, True)
>>> p.stat().st_size
3974305
>>> p.resolve()
PosixPath('/home/khan/projects/files/data/adult.data')
>>> w = PureWindowsPath("C:/Users/ali/Downloads") / "report.pdf"
>>> w
PureWindowsPath('C:/Users/ali/Downloads/report.pdf')
>>> str(w)
'C:\\Users\\ali\\Downloads\\report.pdf'
>>> w.parts
('C:\\', 'Users', 'ali', 'Downloads', 'report.pdf')
>>> sorted(Path(".").glob("*.py"))
[PosixPath('make_sample.py'), PosixPath('organiser.py')]
>>> Path("out/reports/2026").mkdir(parents=True, exist_ok=True)
>>> Path("out/reports/2026").is_dir()
True
```

## Text files

```python
>>> notes = Path("notes.txt")
>>> notes.write_text("first line\nsecond line\n", encoding="utf-8")
23
>>> notes.read_text(encoding="utf-8")
'first line\nsecond line\n'
>>> with open(notes, "a", encoding="utf-8") as f:
...     f.write("third line\n")
...
11
>>> with open(notes, encoding="utf-8") as f:
...     for n, line in enumerate(f, 1):
...         print(n, line.rstrip("\n"))
...
1 first line
2 second line
3 third line
>>> notes.write_text("only this\n", encoding="utf-8")
10
>>> notes.read_text(encoding="utf-8")
'only this\n'
```

## CSV files

```python
>>> import csv
>>> with open("data/adult.data", newline="", encoding="utf-8") as f:
...     rows = list(csv.reader(f, skipinitialspace=True))
...
>>> len(rows)
32562
>>> rows[0]
['39', 'State-gov', '77516', 'Bachelors', '13', 'Never-married', 'Adm-clerical', 'Not-in-family', 'White', 'Male', '2174', '0', '40', 'United-States', '<=50K']
>>> rows[-1]
[]
>>> rows = [r for r in rows if r]
>>> len(rows)
32561
>>> names = ["age", "workclass", "fnlwgt", "education", "education_num", "marital_status", "occupation", "relationship", "race", "sex", "capital_gain", "capital_loss", "hours_per_week", "native_country", "income"]
>>> with open("data/adult.data", newline="", encoding="utf-8") as f:
...     first = next(csv.DictReader(f, fieldnames=names, skipinitialspace=True))
...
>>> first["age"], first["occupation"], first["income"]
('39', 'Adm-clerical', '<=50K')
>>> type(first["age"])
<class 'str'>
>>> with open("over_50k.csv", "w", newline="", encoding="utf-8") as f:
...     w = csv.writer(f)
...     w.writerow(["age", "occupation"])
...     w.writerows([r[0], r[6]] for r in rows if r[14] == ">50K")
...
16
>>> Path("over_50k.csv").read_text(encoding="utf-8").splitlines()[:3]
['age,occupation', '52,Exec-managerial', '31,Prof-specialty']
>>> len(Path("over_50k.csv").read_text(encoding="utf-8").splitlines()) - 1
7841
>>> with open("windows_style.csv", "w", newline="\r\n", encoding="utf-8") as f:
...     csv.writer(f).writerows([["age", "occupation"], ["39", "Adm-clerical"]])
...
>>> Path("windows_style.csv").read_bytes()
b'age,occupation\r\r\n39,Adm-clerical\r\r\n'
```

## JSON

```python
>>> import json
>>> summary = {"file": "adult.data", "rows": 32561, "over_50k": 7841, "share": round(7841 / 32561, 4), "tags": ("census", "uci")}
>>> text = json.dumps(summary, indent=2)
>>> print(text)
{
  "file": "adult.data",
  "rows": 32561,
  "over_50k": 7841,
  "share": 0.2408,
  "tags": [
    "census",
    "uci"
  ]
}
>>> back = json.loads(text)
>>> back["tags"]
['census', 'uci']
>>> back == summary
False
>>> json.dumps({1: "one"})
'{"1": "one"}'
>>> json.loads(json.dumps({1: "one"}))
{'1': 'one'}
>>> from datetime import date
>>> json.dumps({"day": date(2026, 12, 30)})
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib/python3.12/json/__init__.py", line 231, in dumps
    return _default_encoder.encode(obj)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/encoder.py", line 200, in encode
    chunks = self.iterencode(o, _one_shot=True)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/encoder.py", line 258, in iterencode
    return _iterencode(o, 0)
           ^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/encoder.py", line 180, in default
    raise TypeError(f'Object of type {o.__class__.__name__} '
TypeError: Object of type date is not JSON serializable
>>> json.dumps({"day": date(2026, 12, 30)}, default=str)
'{"day": "2026-12-30"}'
>>> Path("summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
123
>>> with open("summary.json", encoding="utf-8") as f:
...     loaded = json.load(f)
...
>>> loaded["over_50k"]
7841
```

## Bytes and encodings

```python
>>> word = "café"
>>> len(word)
4
>>> data = word.encode("utf-8")
>>> data, len(data)
(b'caf\xc3\xa9', 5)
>>> data.decode("utf-8")
'café'
>>> data.decode("cp1252")
'cafÃ©'
>>> old = "café".encode("cp1252")
>>> old
b'caf\xe9'
>>> old.decode("utf-8")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 3: unexpected end of data
>>> old.decode("utf-8", errors="replace")
'caf�'
>>> Path("excel.csv").write_bytes(b"\xef\xbb\xbfname,city\nAli,Peshawar\n")
26
>>> Path("excel.csv").read_text(encoding="utf-8").splitlines()[0]
'\ufeffname,city'
>>> Path("excel.csv").read_text(encoding="utf-8-sig").splitlines()[0]
'name,city'
>>> Path("data/adult.data").read_bytes()[:24]
b'39, State-gov, 77516, Ba'
>>> import locale
>>> locale.getpreferredencoding()
'UTF-8'
```

## pickle

```python
>>> import pickle
>>> from dataclasses import dataclass
>>> @dataclass
... class Person:
...     name: str
...     age: int
...
>>> blob = pickle.dumps([Person("Ali", 39), Person("Bilal", 50)])
>>> len(blob), blob[:24]
(91, b'\x80\x04\x95P\x00\x00\x00\x00\x00\x00\x00]\x94(\x8c\x08__main__')
>>> pickle.loads(blob)
[Person(name='Ali', age=39), Person(name='Bilal', age=50)]
>>> class Trap:
...     def __reduce__(self):
...         return (print, ("this ran while the pickle was loading",))
...
>>> evil = pickle.dumps(Trap())
>>> evil
b'\x80\x04\x95B\x00\x00\x00\x00\x00\x00\x00\x8c\x08builtins\x94\x8c\x05print\x94\x93\x94\x8c%this ran while the pickle was loading\x94\x85\x94R\x94.'
>>> pickle.loads(evil)
this ran while the pickle was loading
```

## ZIP archives

```python
>>> import zipfile
>>> with zipfile.ZipFile("census.zip", "w", compression=zipfile.ZIP_DEFLATED) as z:
...     z.write("data/adult.data", arcname="adult.data")
...     z.write("summary.json")
...
>>> with zipfile.ZipFile("census.zip") as z:
...     for info in z.infolist():
...         print(info.filename, info.file_size, info.compress_size)
...
adult.data 3974305 430702
summary.json 123 103
>>> Path("census.zip").stat().st_size
431023
>>> Path("census.zip").read_bytes()[:4]
b'PK\x03\x04'
>>> with zipfile.ZipFile("census.zip") as z:
...     first = z.read("adult.data").decode("utf-8").splitlines()[0]
...
>>> first
'39, State-gov, 77516, Bachelors, 13, Never-married, Adm-clerical, Not-in-family, White, Male, 2174, 0, 40, United-States, <=50K'
>>> with zipfile.ZipFile("census.zip") as z:
...     z.extractall("unzipped")
...
>>> sorted(p.name for p in Path("unzipped").iterdir())
['adult.data', 'summary.json']
```

## Environment variables and TOML

```python
>>> import os, tomllib
>>> os.environ["HOME"]
'/home/khan'
>>> os.environ.get("ORGANISER_DRY_RUN")
>>> os.environ.get("ORGANISER_DRY_RUN", "0")
'0'
>>> with open("config.toml") as f:
...     config = tomllib.load(f)
...
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
  File "/usr/lib/python3.12/tomllib/_parser.py", line 63, in load
    raise TypeError(
TypeError: File must be opened in binary mode, e.g. use `open('foo.toml', 'rb')`
>>> with open("config.toml", "rb") as f:
...     config = tomllib.load(f)
...
>>> config["organiser"]
{'source': 'downloads', 'report': 'report.json'}
>>> config["categories"]["Images"]
['.jpg', '.jpeg', '.png', '.gif']
>>> len(config["categories"])
8
```

## Project: the folder organiser

```text
$ python3 make_sample.py
created downloads/ with 40 files
$ ls downloads | head -n 12
IMG_2041.jpg
IMG_2042.jpg
IMG_2107.jpg
IMG_2210.JPG
banner.gif
budget.xlsx
census_sample.csv
config_backup.json
cv_bilal.docx
data_dump.sql
driver_installer.msi
fonts.zip
$ ls downloads | wc -l
40
$ ORGANISER_DRY_RUN=1 python3 organiser.py
Documents    11
Images        9
Data          6
Archives      3
Code          3
Installers    2
Video         2
Other         2
Audio         2
40 files would move, report: report.json
$ ls downloads | wc -l
40
$ python3 organiser.py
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
$ ls downloads
Archives
Audio
Code
Data
Documents
Images
Installers
Other
Video
$ find downloads/Documents | sort
downloads/Documents
downloads/Documents/2026-10
downloads/Documents/2026-10/cv_bilal.docx
downloads/Documents/2026-10/invoice_oct.pdf
downloads/Documents/2026-10/lecture_notes.pdf
downloads/Documents/2026-10/notes.txt
downloads/Documents/2026-10/slides_week3.pptx
downloads/Documents/2026-11
downloads/Documents/2026-11/invoice_nov.pdf
downloads/Documents/2026-11/offer_letter.docx
downloads/Documents/2026-11/readme.txt
downloads/Documents/2026-12
downloads/Documents/2026-12/invoice_dec.pdf
downloads/Documents/2026-12/report_draft.docx
downloads/Documents/2026-12/todo.md
$ head -n 16 report.json
{
  "run_at": "2026-12-30T17:07:22",
  "dry_run": false,
  "moved": 40,
  "files": [
    {
      "file": "IMG_2041.jpg",
      "to": "Images/2026-10/IMG_2041.jpg",
      "bytes": 268
    },
    {
      "file": "IMG_2042.jpg",
      "to": "Images/2026-11/IMG_2042.jpg",
      "bytes": 268
    },
    {
$ python3 organiser.py
0 files moved, report: report.json
$ echo 'downloaded again' > downloads/report_draft.docx && touch -d '2026-12-29 21:40' downloads/report_draft.docx
$ python3 organiser.py
Documents     1
1 file moved, report: report.json
$ ls downloads/Documents/2026-12
invoice_dec.pdf
report_draft (1).docx
report_draft.docx
todo.md
```

## Short: organise30.py (in a separate folder)

```text
$ python3 make_sample.py
created downloads/ with 40 files
$ python3 organise30.py
40 files moved
$ ls downloads
Archives
Data
Documents
Images
Media
Other
$ ls downloads/Documents/2026-12
invoice_dec.pdf
report_draft.docx
todo.md
```
