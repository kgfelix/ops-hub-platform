from datetime import datetime
from enum import Enum

class TransactionType(Enum):
    EXPENSE = 1
    REVENUE = 2
    TRANSFER = 3

class BaseEntity():
    def validate(self) -> None:
        raise NotImplementedError()

class Account(BaseEntity):
    def __init__(self, company: int, name: str, balance: float) -> None:
        self.id = 0
        self.company = company
        self.name = name
        self.balance = balance

    def validate(self) -> None:
        print(f'Account company: {self.company}')
        if not self.company or self.company == 0:
            raise ValueError("Account company cannot be empty.")
        if not self.name or not self.name.strip():
            raise ValueError("Account name cannot be empty.")
        if not self.balance:
            raise ValueError("Account balance is required.")

    def debit(self, amount):
        self.balance -= amount

    def credit(self, amount):
        self.balance += amount


class Category(BaseEntity):
    def __init__(
            self,
            name: str,
            type: TransactionType,
            is_default: bool = False,
            company: int = 0,
            is_recurring: bool = False,
            recurrence_in_days: int = 0,
    ) -> None:
        self.id = 0
        self.name = name
        self.type = type
        self.is_default = is_default
        self.company = company
        self.is_recurring = is_recurring
        self.recurrence_in_days = recurrence_in_days

    def validate(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("Category name cannot be empty.")
        if not self.type:
            raise ValueError("Category type is required.")

class Transaction(BaseEntity):
    def __init__(self, description: str, amount: float, account: Account, category: Category, transaction_date: datetime) -> None:
        self.description = description
        self.amount = amount
        self.account = account
        self.category = category
        self.transaction_date = transaction_date

    def validate(self) -> None:
        pass
