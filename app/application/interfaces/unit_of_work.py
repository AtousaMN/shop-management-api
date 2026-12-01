from types import TracebackType
from typing import Protocol, Self

from app.domain.repositories.category_repository import (
    CategoryRepository,
)


class UnitOfWork(Protocol):
    categories: CategoryRepository

    async def __aenter__(self) -> Self:
        ...

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        ...

    async def commit(self) -> None:
        ...

    async def rollback(self) -> None:
        ...
