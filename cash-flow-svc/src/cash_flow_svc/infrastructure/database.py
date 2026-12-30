from _collections_abc import Generator
from contextlib import contextmanager
from decimal import Decimal

from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker
from sqlalchemy import Column, Numeric, Integer, String, Boolean, Float, DateTime, create_engine

DEFAULT_MYSQL_URL = (
    "mysql+pymysql://root:mysecret@127.0.0.1:3306/cash_flow?charset=utf8mb4"
)

class DatabaseManager:
    def __init__(
        self,
        database_url: str = DEFAULT_MYSQL_URL,
        echo: bool = False,
        pool_size: int = 10,
        max_overflow: int = 20,
        pool_recycle: int = 1800,
    ) -> None:
        self._engine = create_engine(
            database_url.strip(),
            echo=echo,
            connect_args={"connect_timeout": 10},
            pool_pre_ping=True,
            pool_size=pool_size,
            max_overflow=max_overflow,
            pool_recycle=pool_recycle
        )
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
    name = Column(String(255), nullable=False)
    balance = Column(Numeric(14,2), nullable=False, default=Decimal("0.00"))
    created_at = Column(DateTime, nullable=False)

class CategoryORM(BaseORM):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    is_default = Column(Boolean, nullable=False)
    company = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime, nullable=False)