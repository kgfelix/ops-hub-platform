from abc import ABC, abstractmethod
from dataclasses import asdict
from datetime import datetime
from typing import Generic, TypeVar

from cash_flow_svc.core.dtos import CategoryDataIn, CategoryDataOut, AccountDataIn, AccountDataOut
from cash_flow_svc.core.entities import TransactionType, Account, Category, Transaction
from cash_flow_svc.core.usecases import CreateCategoryUseCase, CreateAccountUseCase
from cash_flow_svc.infrastructure.repositories import TransactionRepository, CategoryRepository, AccountRepository

# Type variables for Data Transfer Objects and Domain Entities
TData = TypeVar("TData")
TEntity = TypeVar("TEntity")

class BaseAdapter(ABC, Generic[TData, TEntity]):
    """Abstract base adapter handling the common workflow for creation use cases."""

    def __init__(self, usecase):
        self.usecase = usecase

    def create(self, data: TData) -> TData:
        raise NotImplementedError("Subclasses must implement the create method.")

    def _log_creation(self, data: TData) -> None:
        print(f"----> Creating record: {data}")

    @abstractmethod
    def _data_to_entity(self, data: TData) -> TEntity:
        """Convert input DTO to domain entity."""
        raise NotImplementedError("Subclasses must implement the create method.")

    @abstractmethod
    def _entity_to_data(self, entity: TEntity) -> TData:
        """Convert domain entity back to output DTO."""
        raise NotImplementedError("Subclasses must implement the create method.")


class CreateAccountAdapter(BaseAdapter[AccountDataIn, Account]):

    def __init__(self, repository: AccountRepository):
        super().__init__(CreateAccountUseCase(repository))

    def create(self, data: AccountDataIn) -> AccountDataOut:
        self._log_creation(data)
        entity = self._data_to_entity(data)
        print(f" ---------------------------> {entity}")
        result_entity = self.usecase.execute(entity)
        return self._entity_to_data(result_entity)

    def _data_to_entity(self, data: AccountDataIn) -> Account:
        return Account(company=data.company, name=data.name, balance=data.balance)

    def _entity_to_data(self, entity: Account) -> AccountDataOut:
        return AccountDataOut(**asdict(entity))

class CreateCategoryAdapter(BaseAdapter[CategoryDataIn, Category]):

    def __init__(self, repository: CategoryRepository):
        super().__init__(CreateCategoryUseCase(repository))

    def create(self, data: CategoryDataIn) -> CategoryDataOut:
        self._log_creation(data)
        entity = self._data_to_entity(data)
        result_entity = self.usecase.execute(entity)
        return self._entity_to_data(result_entity)

    def _data_to_entity(self, data: CategoryDataIn) -> Category:
        return Category(
            data.name,
            data.is_default,
            data.company
        )

    def _entity_to_data(self, entity: Category) -> CategoryDataOut:
        return CategoryDataOut(**asdict(entity))
