from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import Decimal
from enum import Enum


class TransactionType(Enum):
  EXPENSE = 1
  REVENUE = 2
  TRANSFER = 3


class BaseEntity(ABC):

  @abstractmethod
  def validate(self) -> None:
    pass


@dataclass
class Account(BaseEntity):
  company: int
  name: str
  balance: Decimal = Decimal("0.00")
  created_at: datetime = field(default_factory=datetime.now)
  id: int = 0

  def validate(self) -> None:
    if not self.company:
      raise ValueError("Account company cannot be empty.")
    if not self.name or not self.name.strip():
      raise ValueError("Account name cannot be empty.")
    if self.balance is None:
      raise ValueError("Account balance is required.")

  def debit(self, amount: Decimal) -> None:
    self.balance -= amount

  def credit(self, amount: Decimal) -> None:
    self.balance += amount


@dataclass
class Category(BaseEntity):
  name: str
  is_default: bool = False
  company: int = 0
  created_at: datetime = field(default_factory=datetime.now)
  id: int = 0

  def validate(self) -> None:
    if not self.name or not self.name.strip():
      raise ValueError("Category name cannot be empty.")


@dataclass
class Transaction(BaseEntity):
  transaction_type: TransactionType
  transaction_descript: str
  amount: Decimal
  transaction_date: date
  account: Account
  category: Category
  is_paid: bool = False
  company: int = 0
  is_recurring: bool = False
  recurrence_in_days: int = 0
  comments: str = ""
  created_at: datetime = field(default_factory=datetime.now)
  id: int = 0
  
  def validate(self) -> None:
    if not self.transaction_descript or not self.transaction_descript.strip():
      raise ValueError("Description cannot be empty.")
    if self.amount is None or self.amount <= 0:
      raise ValueError("Amount must be greater than zero.")
    if not self.account:
      raise ValueError("Account cannot be empty.")
    if not self.category:
      raise ValueError("Category cannot be empty.")
