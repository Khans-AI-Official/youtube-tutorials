"""Generate a month of random (but repeatable) transactions and print a statement."""
import random
from datetime import date, timedelta

from bank import SavingsAccount

random.seed(12)
acct = SavingsAccount("Ali Khan", opening=8_000, rate=0.015)
day = date(2026, 11, 1)
for _ in range(14):
    day += timedelta(days=random.randint(1, 3))
    if random.random() < 0.4:
        acct.deposit(random.randrange(1_000, 15_000, 500), day)
    else:
        amount = random.randrange(500, 9_000, 250)
        try:
            acct.withdraw(amount, day)
        except ValueError as err:
            print("declined:", err)
acct.add_interest(date(2026, 11, 30))
print(acct.statement())
