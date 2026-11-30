from typing import NamedTuple

class AccountDataIn(NamedTuple):
    company: int
    name: str
    balance: float

class AccountDataOut(NamedTuple):
    id: int

class CategoryDataIn(NamedTuple):
    name: str
    type: float
    is_default: bool
    company: int
    is_recurring: bool
    recurrence_in_days: bool

class CategoryDataOut(NamedTuple):
    id: int

class TransactionData(NamedTuple):
    description: str
    amount: float
    account: AccountDataIn
    category: CategoryDataOut
