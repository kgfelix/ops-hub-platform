from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class CreateAccountRequest(_message.Message):
    __slots__ = ("company", "name", "balance")
    COMPANY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    BALANCE_FIELD_NUMBER: _ClassVar[int]
    company: int
    name: str
    balance: float
    def __init__(self, company: _Optional[int] = ..., name: _Optional[str] = ..., balance: _Optional[float] = ...) -> None: ...

class CreateAccountResponse(_message.Message):
    __slots__ = ("status", "error", "id")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    status: int
    error: _containers.RepeatedScalarFieldContainer[str]
    id: int
    def __init__(self, status: _Optional[int] = ..., error: _Optional[_Iterable[str]] = ..., id: _Optional[int] = ...) -> None: ...
