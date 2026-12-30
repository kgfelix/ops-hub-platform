from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from enum import Enum

@dataclass(frozen=True, slots=True)
class AccountDataIn:
    company: int
    name: str
    balance: Decimal = Decimal("0.00")

@dataclass(frozen=True, slots=True)
class AccountDataOut:
    id: int
    company: int
    name: str
    balance: Decimal
    created_at: datetime

@dataclass(frozen=True, slots=True)
class CategoryDataIn:
    name: str
    is_default: bool
    company: int

@dataclass(frozen=True, slots=True)
class CategoryDataOut:
    id: int
    name: str
    is_default: bool
    company: int
    created_at: datetime

@dataclass(frozen=True, slots=True)
class TransactionDataIn:
    transaction_type: int
    transaction_descript: str
    amount: float
    transaction_date: date
    account_id: int
    category_id: int
    company: int
    created_at: datetime
    is_paid: bool = False
    is_recurring: bool = False
    recurrence_in_days: int = 0
    comments: str = ""
 
@dataclass(frozen=True, slots=True)
class TransactionDataOut:
    id: int
    transaction_type: int
    transaction_descript: str
    amount: float
    transaction_date: date
    account_id: int
    category_id: int
    company: int
    is_paid: bool
    is_recurring: bool
    recurrence_in_days: int
    comments: str
    created_at: datetime
