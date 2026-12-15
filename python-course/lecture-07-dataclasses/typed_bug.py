from census import Income, Person


def average_hours(people: list[Person]) -> float:
    return sum(p.hours_per_week for p in people) / len(people)


def share_high(people: list[Person]) -> float:
    high = [p for p in people if p.income == ">50K"]
    return len(high) / len(people)


def label(age: int | None) -> str:
    return "age " + age
