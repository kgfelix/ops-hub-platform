from _collections_abc import Generator
from contextlib import contextmanager

from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker
from sqlalchemy import Column, Integer, String, Boolean, Float, create_engine

class DatabaseManager:
    def __init__(self, database_url: str = "sqlite:///cash_flow.db", echo: bool = False) -> None:
        connect_args = {"check_same_thread": False} if database_url.startswith("sqlite") else {}
        self._engine = create_engine(database_url, echo=echo, connect_args=connect_args)
        self._session_factory = sessionmaker(
            bind=self._engine,
            autoflush=False,
            autocommit=False,
            expire_on_commit=False,
        )

    def get_session(self) -> Session:
        return self._session_factory()

    @contextmanager
    def session_scope(self) -> Generator[Session, None, None]:
        """Context manager that commits on success, rolls back on error,
        and always closes.
        """
        session = self._session_factory()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()


class BaseORM(DeclarativeBase):
    pass

class AccountORM(BaseORM):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    company = Column(Integer, nullable=False)
    name = Column(String, nullable=False)
    balance = Column(Float, nullable=False)

class CategoryORM(BaseORM):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    type = Column(Integer, nullable=False)
    is_default = Column(Boolean, nullable=False)
    company = Column(Integer, nullable=False)
    is_recurring = Column(Boolean, nullable=False)
    recurrence_in_days = Column(Integer, nullable=False)
