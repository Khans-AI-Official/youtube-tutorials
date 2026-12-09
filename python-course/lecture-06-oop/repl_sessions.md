# REPL sessions from Lecture 6

Typed into the Python 3.12 REPL. Output is copied from the real run.

## A first class

```python
>>> class Account:
...     def __init__(self, owner, balance=0):
...         self.owner = owner
...         self.balance = balance
...     def deposit(self, amount):
...         self.balance += amount
...
>>> a = Account("Ali", 500)
>>> b = Account("Bilal")
>>> a.deposit(250)
>>> a.balance
750
>>> b.balance
0
>>> a.__dict__
{'owner': 'Ali', 'balance': 750}
>>> Account.deposit(b, 100)
>>> b.balance
100
>>> a
<__main__.Account object at 0x7f320031e2d0>
```

## __repr__ and __str__

```python
>>> class Account:
...     def __init__(self, owner, balance=0):
...         self.owner = owner
...         self.balance = balance
...     def __repr__(self):
...         return f"Account({self.owner!r}, {self.balance})"
...     def __str__(self):
...         return f"{self.owner}: Rs {self.balance:,}"
...
>>> a = Account("Ali", 1500)
>>> a
Account('Ali', 1500)
>>> print(a)
Ali: Rs 1,500
>>> str(a)
'Ali: Rs 1,500'
>>> repr(a)
"Account('Ali', 1500)"
>>> [a, Account("Bilal", 200)]
[Account('Ali', 1500), Account('Bilal', 200)]
>>> f"{a}"
'Ali: Rs 1,500'
>>> f"{a!r}"
"Account('Ali', 1500)"
```

## Properties and encapsulation

```python
>>> from bank import Account
>>> a = Account("Ali Khan", 500)
>>> a.balance
500
>>> a.balance = 1_000_000
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: property 'balance' of 'Account' object has no setter
>>> a.withdraw(2000)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/khan/projects/bank/bank.py", line 92, in withdraw
    raise ValueError(f"insufficient funds: balance {self._balance:.2f}, asked {amount:.2f}")
ValueError: insufficient funds: balance 500.00, asked 2000.00
>>> a.deposit(-50)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/khan/projects/bank/bank.py", line 83, in deposit
    self.check_amount(amount)
  File "/home/khan/projects/bank/bank.py", line 71, in check_amount
    raise ValueError(f"amount must be positive, got {amount}")
ValueError: amount must be positive, got -50
>>> a._balance
500
```

## classmethod and staticmethod

```python
>>> from bank import Account
>>> b = Account.from_string("Bilal Ahmed, 1200")
>>> b
Account('Bilal Ahmed', 1200.00)
>>> b.number
1001
>>> Account.check_amount(300)
>>> Account.check_amount(0)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/khan/projects/bank/bank.py", line 71, in check_amount
    raise ValueError(f"amount must be positive, got {amount}")
ValueError: amount must be positive, got 0
>>> Account.bank_name
"Khan's AI Bank"
>>> b.bank_name
"Khan's AI Bank"
```

## Inheritance and super()

```python
>>> from bank import Account, SavingsAccount, CheckingAccount
>>> s = SavingsAccount("Ali Khan", 10_000, rate=0.015)
>>> isinstance(s, Account)
True
>>> s.add_interest()
150.0
>>> s
SavingsAccount('Ali Khan', 10150.00)
>>> c = CheckingAccount("Bilal Ahmed", 1000)
>>> c.withdraw(3000)
>>> c
CheckingAccount('Bilal Ahmed', -2000.00)
>>> SavingsAccount.__mro__
(<class 'bank.SavingsAccount'>, <class 'bank.Account'>, <class 'object'>)
```

## Method resolution order

```python
>>> class A:
...     def hi(self): return "A"
...
>>> class B(A):
...     def hi(self): return "B"
...
>>> class C(A):
...     def hi(self): return "C"
...
>>> class D(B, C):
...     pass
...
>>> D().hi()
'B'
>>> [k.__name__ for k in D.__mro__]
['D', 'B', 'C', 'A', 'object']
```

## Abstract base classes

```python
>>> from bank import Transaction, Deposit
>>> Transaction(100, "2026-11-01")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: Can't instantiate abstract class Transaction without an implementation for abstract method 'apply'
>>> class Fee(Transaction):
...     pass
...
>>> Fee(50, "2026-11-01")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: Can't instantiate abstract class Fee without an implementation for abstract method 'apply'
>>> d = Deposit(100, "2026-11-01")
>>> d
Deposit(100.00, 2026-11-01)
>>> d.apply(500)
600
```

## Composition: the ledger

```python
>>> from bank import Account
>>> a = Account("Ali Khan", 1000)
>>> a.deposit(500, "2026-11-02")
>>> a.withdraw(200, "2026-11-03")
>>> len(a.ledger)
2
>>> for tx in a.ledger:
...     print(tx)
...
Deposit(500.00, 2026-11-02)
Withdrawal(200.00, 2026-11-03)
>>> print(a.statement())
Khan's AI Bank | statement for #1001 Ali Khan
date        type              amount       balance
            opening                       1,000.00
2026-11-02  Deposit          +500.00      1,500.00
2026-11-03  Withdrawal       -200.00      1,300.00
2 transactions, closing balance Rs 1,300.00
```
