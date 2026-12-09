"""A small bank: accounts, transactions and a printable statement."""
from abc import ABC, abstractmethod
from datetime import date


class Transaction(ABC):
    """One line on a statement. Subclasses decide how it changes a balance."""

    def __init__(self, amount, day):
        self.amount = amount
        self.day = day

    @abstractmethod
    def apply(self, balance):
        """Return the new balance after this transaction."""

    def __repr__(self):
        return f"{type(self).__name__}({self.amount:.2f}, {self.day})"


class Deposit(Transaction):
    def apply(self, balance):
        return balance + self.amount


class Withdrawal(Transaction):
    def apply(self, balance):
        return balance - self.amount


class Interest(Transaction):
    def apply(self, balance):
        return balance + self.amount


class Ledger:
    """Holds an account's transactions, in order (composition, not inheritance)."""

    def __init__(self):
        self._items = []

    def add(self, tx):
        self._items.append(tx)

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)


class Account:
    bank_name = "Khan's AI Bank"
    _next_number = 1001

    def __init__(self, owner, opening=0.0):
        self.owner = owner
        self.number = Account._next_number
        Account._next_number += 1
        self.opening = opening
        self._balance = opening
        self.ledger = Ledger()

    @property
    def balance(self):
        return self._balance

    @staticmethod
    def check_amount(amount):
        if amount <= 0:
            raise ValueError(f"amount must be positive, got {amount}")

    @classmethod
    def from_string(cls, text):
        owner, opening = text.split(",")
        return cls(owner.strip(), float(opening))

    def _record(self, tx):
        self._balance = tx.apply(self._balance)
        self.ledger.add(tx)

    def deposit(self, amount, day=None):
        self.check_amount(amount)
        self._record(Deposit(amount, day or date.today()))

    def can_withdraw(self, amount):
        return amount <= self._balance

    def withdraw(self, amount, day=None):
        self.check_amount(amount)
        if not self.can_withdraw(amount):
            raise ValueError(f"insufficient funds: balance {self._balance:.2f}, asked {amount:.2f}")
        self._record(Withdrawal(amount, day or date.today()))

    def __repr__(self):
        return f"{type(self).__name__}({self.owner!r}, {self._balance:.2f})"

    def __str__(self):
        return f"#{self.number} {self.owner}: Rs {self._balance:,.2f}"

    def statement(self):
        lines = [f"{self.bank_name} | statement for #{self.number} {self.owner}",
                 f"{'date':<12}{'type':<12}{'amount':>12}{'balance':>14}",
                 f"{'':<12}{'opening':<12}{'':>12}{self.opening:>14,.2f}"]
        balance = self.opening
        for tx in self.ledger:
            balance = tx.apply(balance)
            sign = "-" if isinstance(tx, Withdrawal) else "+"
            lines.append(f"{tx.day!s:<12}{type(tx).__name__:<12}{sign + format(tx.amount, ',.2f'):>12}{balance:>14,.2f}")
        lines.append(f"{len(self.ledger)} transactions, closing balance Rs {balance:,.2f}")
        return "\n".join(lines)


class SavingsAccount(Account):
    def __init__(self, owner, opening=0.0, rate=0.01):
        super().__init__(owner, opening)
        self.rate = rate

    def add_interest(self, day=None):
        earned = round(self._balance * self.rate, 2)
        self._record(Interest(earned, day or date.today()))
        return earned


class CheckingAccount(Account):
    def __init__(self, owner, opening=0.0, overdraft=5000.0):
        super().__init__(owner, opening)
        self.overdraft = overdraft

    def can_withdraw(self, amount):
        return amount <= self._balance + self.overdraft
