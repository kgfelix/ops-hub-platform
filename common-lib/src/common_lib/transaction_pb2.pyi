from google.type import date_pb2 as _date_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CreateTransactionRequest(_message.Message):
    __slots__ = ("transaction_type", "transaction_descript", "amount", "transaction_date", "account", "category", "is_paid", "bcompany", "is_recurring", "recurrence_in_days", "comments")
    TRANSACTION_TYPE_FIELD_NUMBER: _ClassVar[int]
    TRANSACTION_DESCRIPT_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    TRANSACTION_DATE_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    IS_PAID_FIELD_NUMBER: _ClassVar[int]
    BCOMPANY_FIELD_NUMBER: _ClassVar[int]
    IS_RECURRING_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_IN_DAYS_FIELD_NUMBER: _ClassVar[int]
    COMMENTS_FIELD_NUMBER: _ClassVar[int]
    transaction_type: int
    transaction_descript: str
    amount: float
    transaction_date: _date_pb2.Date
    account: int
    category: int
    is_paid: bool
    bcompany: int
    is_recurring: bool
    recurrence_in_days: int
    comments: str
    def __init__(self, transaction_type: _Optional[int] = ..., transaction_descript: _Optional[str] = ..., amount: _Optional[float] = ..., transaction_date: _Optional[_Union[_date_pb2.Date, _Mapping]] = ..., account: _Optional[int] = ..., category: _Optional[int] = ..., is_paid: _Optional[bool] = ..., bcompany: _Optional[int] = ..., is_recurring: _Optional[bool] = ..., recurrence_in_days: _Optional[int] = ..., comments: _Optional[str] = ...) -> None: ...

class CreateTransactionResponse(_message.Message):
    __slots__ = ("status", "error", "id")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    status: int
    error: _containers.RepeatedScalarFieldContainer[str]
    id: int
    def __init__(self, status: _Optional[int] = ..., error: _Optional[_Iterable[str]] = ..., id: _Optional[int] = ...) -> None: ...
