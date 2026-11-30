from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class CreateCategoryRequest(_message.Message):
    __slots__ = ("name", "type", "is_default", "company", "is_recurring", "recurrence_in_days")
    NAME_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    IS_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    COMPANY_FIELD_NUMBER: _ClassVar[int]
    IS_RECURRING_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_IN_DAYS_FIELD_NUMBER: _ClassVar[int]
    name: str
    type: int
    is_default: bool
    company: int
    is_recurring: bool
    recurrence_in_days: int
    def __init__(self, name: _Optional[str] = ..., type: _Optional[int] = ..., is_default: bool = ..., company: _Optional[int] = ..., is_recurring: bool = ..., recurrence_in_days: _Optional[int] = ...) -> None: ...

class CreateCategoryResponse(_message.Message):
    __slots__ = ("status", "error", "id")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    status: int
    error: _containers.RepeatedScalarFieldContainer[str]
    id: int
    def __init__(self, status: _Optional[int] = ..., error: _Optional[_Iterable[str]] = ..., id: _Optional[int] = ...) -> None: ...
