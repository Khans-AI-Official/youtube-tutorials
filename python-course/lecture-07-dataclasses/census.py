"""Typed records for the UCI Adult (Census Income) dataset."""
from dataclasses import dataclass, field
from enum import Enum


class Income(Enum):
    LOW = "<=50K"
    HIGH = ">50K"


class WorkClass(Enum):
    PRIVATE = "Private"
    SELF_EMP_NOT_INC = "Self-emp-not-inc"
    SELF_EMP_INC = "Self-emp-inc"
    FEDERAL_GOV = "Federal-gov"
    LOCAL_GOV = "Local-gov"
    STATE_GOV = "State-gov"
    WITHOUT_PAY = "Without-pay"
    NEVER_WORKED = "Never-worked"


@dataclass(frozen=True, order=True)
class Person:
    age: int
    workclass: WorkClass
    education: str
    education_num: int
    occupation: str
    hours_per_week: int
    income: Income
    tags: list[str] = field(default_factory=list, compare=False)

    @property
    def is_full_time(self) -> bool:
        return self.hours_per_week >= 40


COLUMNS = ["age", "workclass", "fnlwgt", "education", "education_num",
           "marital_status", "occupation", "relationship", "race", "sex",
           "capital_gain", "capital_loss", "hours_per_week", "native_country", "income"]
