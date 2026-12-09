# Lecture 6: Object-oriented Python

Advanced Programming in Python, Khan's AI. Code from the video, tested with Python 3.12.

| File | What it shows |
|---|---|
| `bank.py` | `Transaction` (an abstract base class) with `Deposit`, `Withdrawal` and `Interest`; `Ledger` (composition); `Account` with `@property`, `@classmethod`, `@staticmethod`, `__repr__` and `__str__`; `SavingsAccount` and `CheckingAccount` (inheritance and `super()`) |
| `statement.py` | a month of random but repeatable transactions (`random.seed(12)`), then a printed statement |
| `repl_sessions.md` | the REPL sessions from the video, with their real output |

Run with `python statement.py`. No packages to install.

With seed 12 the statement shows 14 transactions, one declined withdrawal (balance 1,500.00, asked 8,500.00),
247.50 of interest on 30 November 2026, and a closing balance of Rs 16,747.50.
