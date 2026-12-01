from types import TracebackType
from typing import Self

from app.domain.repositories.category_repository import CategoryRepository
from app.infrastructure.database.session import AsyncSessionLocal
from app.infrastructure.repositories.sqlalchemy_category_repository import (
    SQLAlchemyCategoryRepository,
)


class SQLAlchemyUnitOfWork:

    categories: CategoryRepository

    async def __aenter__(self) -> Self:
        self.session = AsyncSessionLocal()

        self.categories = SQLAlchemyCategoryRepository(
            self.session
        )

        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        try:
            await self.rollback()
        finally:
            await self.session.close()

    async def commit(self) -> None:
        await self.session.commit()

    async def rollback(self) -> None:
        await self.session.rollback()
