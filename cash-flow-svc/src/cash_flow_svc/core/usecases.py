from abc import ABC
from typing import TypeVar, Generic

from cash_flow_svc.core.entities import Transaction, Category, Account
from cash_flow_svc.infrastructure.repositories import TransactionRepository, CategoryRepository, AccountRepository

class ObjectAlreadyExistsError(Exception):
    """Raised when trying to create an object that already exists."""
    pass

TRepository = TypeVar("TRepository")
TEntity = TypeVar("TEntity")

class BaseUseCase(ABC, Generic[TRepository, TEntity]):
    def __init__(self, repository: TRepository):
        self.repository = repository

    def execute(self, transaction: TEntity) -> TEntity:
        raise NotImplementedError("Subclasses must implement the execute method.")

class CreateAccountUseCase:
    def __init__(self, repository: AccountRepository):
        self.repository = repository

    def execute(self, account: Account) -> Account:
        account.validate()

        if self.repository.exists_by_company_and_name(account.company, account.name):
            raise ObjectAlreadyExistsError(
                f"Account with company '{account.company}' and name '{account.name}' already exists."
            )

        with self.repository.atomic():
            return self.repository.save(account)

class CreateTransactionUseCase:
    def __init__(self, repository: TransactionRepository):
        self.repository = repository

    def execute(self, transaction: Transaction):
        if transaction.validate():
            self.repository.save(transaction)


class CreateCategoryUseCase:
    def __init__(self, repository: CategoryRepository):
        self.repository = repository

    def execute(self, category: Category):
        category.validate()

        if self.repository.exists_by_name_and_type(category.name, category.type):
            raise ObjectAlreadyExistsError(
                f"Category '{category.name}' with type '{category.type}' already exists."
            )

        with self.repository.atomic():
            self.repository.save(category)
