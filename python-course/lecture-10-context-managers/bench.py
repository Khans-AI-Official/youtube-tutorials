"""Benchmark three CSV readers on UCI Adult, in a sandbox that always cleans up."""
import csv
import shutil
import sqlite3
import sys
import tempfile
import time
from contextlib import closing, contextmanager
from datetime import datetime
from pathlib import Path

import pandas as pd

SOURCE = Path("data/adult.data")
COPIES = 10
SCHEMA = "CREATE TABLE IF NOT EXISTS runs (reader TEXT, seconds REAL, run_at TEXT)"
NAMES = ["age", "workclass", "fnlwgt", "education", "education_num", "marital_status",
         "occupation", "relationship", "race", "sex", "capital_gain", "capital_loss",
         "hours_per_week", "native_country", "income"]


@contextmanager
def timer(label, results):
    start = time.perf_counter()
    try:
        yield
    finally:
        seconds = time.perf_counter() - start
        results.append((label, seconds))
        print(f"{label:<15} {seconds:6.3f} s")


@contextmanager
def sandbox():
    folder = Path(tempfile.mkdtemp(prefix="bench_"))
    print("sandbox:", folder)
    try:
        yield folder
    finally:
        shutil.rmtree(folder)
        print("sandbox removed:", not folder.exists())


def make_big_file(folder):
    lines = [line for line in SOURCE.read_text(encoding="utf-8").splitlines() if line]
    big = folder / "adult_x10.csv"
    big.write_text("\n".join(lines * COPIES) + "\n", encoding="utf-8")
    return big, len(lines) * COPIES


def with_csv_reader(path):
    with open(path, newline="", encoding="utf-8") as f:
        return sum(int(row[0]) for row in csv.reader(f, skipinitialspace=True))


def with_dictreader(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, fieldnames=NAMES, skipinitialspace=True)
        return sum(int(row["age"]) for row in reader)


def with_pandas(path):
    df = pd.read_csv(path, header=None, names=NAMES, skipinitialspace=True)
    return int(df["age"].sum())


READERS = {"csv.reader": with_csv_reader,
           "csv.DictReader": with_dictreader,
           "pandas": with_pandas}


def save(results, db="results.db"):
    run_at = datetime.now().isoformat(timespec="seconds")
    with closing(sqlite3.connect(db)) as conn:     # closing() closes the connection
        with conn:                                 # the connection commits or rolls back
            conn.execute(SCHEMA)
            conn.executemany("INSERT INTO runs VALUES (?, ?, ?)",
                             [(label, seconds, run_at) for label, seconds in results])
        return conn.execute("SELECT count(*) FROM runs").fetchone()[0]


def main():
    results, totals = [], []
    with sandbox() as folder:
        big, rows = make_big_file(folder)
        print(f"{rows:,} rows, {big.stat().st_size / 1e6:.1f} MB")
        for label, reader in READERS.items():
            with timer(label, results):
                totals.append(reader(big))
        print("same answer from all three:", len(set(totals)) == 1, totals[0])
        if "--fail" in sys.argv:
            raise RuntimeError("simulated crash inside the sandbox")
    print("rows in results.db:", save(results))


if __name__ == "__main__":
    main()
