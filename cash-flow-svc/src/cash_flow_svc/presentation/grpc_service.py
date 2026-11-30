from collections.abc import Callable
import grpc
from sqlalchemy.orm import Session

from cash_flow_svc.core.adapters import CreateAccountAdapter, CreateCategoryAdapter
from cash_flow_svc.core.dtos import AccountDataIn, CategoryDataIn
from cash_flow_svc.infrastructure.repositories import AccountRepository, CategoryRepository
from common_lib.account_pb2 import CreateAccountResponse
from common_lib.account_pb2_grpc import AccountServiceServicer
from common_lib.category_pb2 import CreateCategoryResponse
from common_lib.category_pb2_grpc import CategoryServiceServicer


class AccountGrpcController(AccountServiceServicer):
    def __init__(
        self,
        session_scope: Callable,
        repository_factory: Callable[[Session], AccountRepository] = AccountRepository,
        adapter_factory: Callable[[AccountRepository], CreateAccountAdapter] = CreateAccountAdapter,
    ) -> None:
        self._session_scope = session_scope
        self._repository_factory = repository_factory
        self._adapter_factory = adapter_factory

    def CreateAccount(self, request, context) -> CreateAccountResponse:
        try:
            with self._session_scope() as session:
                repo = self._repository_factory(session)
                adapter = self._adapter_factory(repo)

                data = AccountDataIn(
                    company=request.company,
                    name=request.name,
                    balance=request.balance,
                )
                result = adapter.create(data)

            return CreateAccountResponse(
                status=1,
                id=result.id,
                error=[],
            )

        except ValueError as e:
            context.abort(grpc.StatusCode.INVALID_ARGUMENT, str(e))
            raise

class CategoryGrpcController(CategoryServiceServicer):
    def __init__(
        self,
        session_scope: Callable,
        repository_factory: Callable[[Session], CategoryRepository] = CategoryRepository,
        adapter_factory: Callable[[CategoryRepository], CreateCategoryAdapter] = CreateCategoryAdapter,
    ) -> None:
        self._session_scope = session_scope
        self._repository_factory = repository_factory
        self._adapter_factory = adapter_factory

    def CreateCategory(self, request, context) -> CreateCategoryResponse:
        try:
            with self._session_scope() as session:
                repo = self._repository_factory(session)
                adapter = self._adapter_factory(repo)

                data = CategoryDataIn(
                    name=request.name,
                    type=request.type,
                    is_default=request.is_default,
                    company=request.company,
                    is_recurring=request.is_recurring,
                    recurrence_in_days=request.recurrence_in_days,
                )
                result = adapter.create(data)

            return CreateCategoryResponse(
                status=1,
                id=result.id,
                error=[],
            )

        except ValueError as e:
            context.abort(grpc.StatusCode.INVALID_ARGUMENT, str(e))
            raise
