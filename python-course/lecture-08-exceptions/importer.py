"""A CSV importer that skips and logs malformed rows instead of crashing."""
import csv
import logging
import sys
from collections import Counter

log = logging.getLogger("importer")


class BadRowError(Exception):
    """A row that cannot be imported. Carries the line number and the reason."""

    def __init__(self, line_no: int, reason: str):
        super().__init__(f"line {line_no}: {reason}")
        self.line_no = line_no
        self.reason = reason


def setup_logging(logfile: str = "import.log") -> None:
    log.setLevel(logging.DEBUG)
    fmt = logging.Formatter("%(asctime)s %(levelname)-7s %(name)s: %(message)s", "%H:%M:%S")
    console = logging.StreamHandler(sys.stdout)
    console.setLevel(logging.INFO)
    console.setFormatter(fmt)
    to_file = logging.FileHandler(logfile, mode="w")
    to_file.setLevel(logging.DEBUG)
    to_file.setFormatter(fmt)
    log.addHandler(console)
    log.addHandler(to_file)


def parse(line_no: int, values: list[str]) -> dict:
    if len(values) != 15:
        raise BadRowError(line_no, f"expected 15 columns, got {len(values)}")
    try:
        age = int(values[0])
        hours = int(values[12])
    except ValueError as err:
        raise BadRowError(line_no, f"not a number ({err})") from err
    if not values[1]:
        raise BadRowError(line_no, "workclass is empty")
    if not 1 <= hours <= 99:
        raise BadRowError(line_no, f"hours_per_week out of range: {hours}")
    return {"age": age, "workclass": values[1], "hours": hours, "income": values[14]}


def import_file(path: str) -> list[dict]:
    rows, problems = [], Counter()
    log.info("importing %s", path)
    try:
        f = open(path, newline="")
    except FileNotFoundError:
        log.error("file not found: %s", path)
        raise
    with f:
        for line_no, values in enumerate(csv.reader(f, skipinitialspace=True), start=1):
            if not values:
                log.debug("line %d: blank, skipped", line_no)
                continue
            try:
                rows.append(parse(line_no, values))
            except BadRowError as err:
                log.warning("skipped %s", err)
                problems[err.reason.split(",")[0].split(" (")[0].split(":")[0]] += 1
    log.info("done: %d rows imported, %d skipped", len(rows), sum(problems.values()))
    for reason, n in problems.most_common():
        log.info("  %3d x %s", n, reason)
    return rows


if __name__ == "__main__":
    setup_logging()
    rows = import_file(sys.argv[1] if len(sys.argv) > 1 else "data/adult_dirty.data")
