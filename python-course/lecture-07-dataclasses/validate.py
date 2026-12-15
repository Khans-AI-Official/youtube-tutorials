"""Load adult.data with Pydantic, keep the good rows as Person records, report every bad row."""
import csv
from collections import Counter

from pydantic import BaseModel, Field, ValidationError

from census import COLUMNS, Income, Person, WorkClass


class Row(BaseModel):
    age: int = Field(ge=17, le=90)
    workclass: WorkClass
    education: str
    education_num: int = Field(ge=1, le=16)
    occupation: str = Field(pattern=r"^[A-Za-z-]+$")
    hours_per_week: int = Field(ge=1, le=99)
    income: Income


def load(path: str) -> tuple[list[Person], list[tuple[int, str]]]:
    people: list[Person] = []
    bad: list[tuple[int, str]] = []
    with open(path, newline="") as f:
        for line_no, values in enumerate(csv.reader(f, skipinitialspace=True), start=1):
            if not values:
                continue
            raw = dict(zip(COLUMNS, values))
            try:
                row = Row.model_validate(raw)
            except ValidationError as err:
                first = err.errors()[0]
                bad.append((line_no, f"{first['loc'][0]}={first['input']!r} ({first['type']})"))
                continue
            people.append(Person(**row.model_dump()))
    return people, bad


if __name__ == "__main__":
    people, bad = load("data/adult.data")
    print(f"good rows: {len(people):,}")
    print(f"bad rows:  {len(bad):,}")
    for line_no, reason in bad[:5]:
        print(f"  line {line_no}: {reason}")
    print("reasons:", Counter(r.split("=")[0] for _, r in bad).most_common())
    with open("bad_rows.txt", "w") as out:
        for line_no, reason in bad:
            out.write(f"{line_no}\t{reason}\n")
    high = sum(p.income is Income.HIGH for p in people)
    print(f"earning >50K: {high:,} of {len(people):,} ({high / len(people):.1%})")
    print("oldest:", max(people, key=lambda p: p.age))
