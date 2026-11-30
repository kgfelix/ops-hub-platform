from contextlib import contextmanager
from typing import ContextManager, Any, Generator, Generic, TypeVar
from sqlalchemy.orm import Session
from sqlalchemy import select

from cash_flow_svc.core.entities import Category, Transaction, TransactionType, Account
from cash_flow_svc.infrastructure.database import CategoryORM, AccountORM

T = TypeVar("T")

class BaseRepository(Generic[T]):
    def __init__(self, session: Session) -> None:
        self._session = session

    def save(self, entity: T) -> T:
        raise NotImplementedError("Subclasses must implement the save method.")

    @contextmanager
    def atomic(self) -> Generator[None, Any, None]:
        try:
            yield
            self._session.commit()
        except Exception:
            self._session.rollback()
            raise

class AccountRepository(BaseRepository[Account]):
    def __init__(self, session: Session):
        super().__init__(session)
        self._session = session

    def exists_by_company_and_name(self, company: int, name: str) -> bool:
        print(f'----> Checking Account for Company {company} and Name {name}')
        stmt = select(AccountORM).where(
            AccountORM.company == company,
            AccountORM.name == name
        )
        result = self._session.scalars(stmt).first()
        return result is not None

    def save(self, entity: Account) -> Account:
        orm_obj = AccountORM(
            company=entity.company,
            name=entity.name,
            balance=entity.balance
        )
        self._session.add(orm_obj)
        self._session.flush()
        entity.id = orm_obj.id
        print(f'----> Saving Account: {entity.id}')
        entity.id = entity.id

        return entity

class CategoryRepository:
    def __init__(self, session: Session):
        self._session = session

    def exists_by_name_and_type(self, name: str, type: TransactionType) -> bool:
        stmt = select(CategoryORM).where(
            CategoryORM.name == name,
            CategoryORM.type == type.value
        )
        result = self._session.scalars(stmt).first()
        return result is not None

    def save(self, category: Category) -> Category:
        orm_obj = CategoryORM(
            name=category.name,
            type=category.type.value,
            is_default=category.is_default
        )
        merged_obj = self._session.merge(orm_obj)
        category.id = merged_obj.id

        return category

class TransactionRepository:

    def save(self, transaction: Transaction) -> Transaction:
        print(f'----> Saving Transaction: {transaction}')
        return transaction

