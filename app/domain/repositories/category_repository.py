from typing import Protocol
from uuid import UUID

from app.domain.entities.category import Category


class CategoryRepository(Protocol):

    async def add(self, category: Category) -> None:
        ...

    async def get_by_id(
        self, category_id: UUID
    ) -> Category | None:
        ...

    async def get_by_name(
        self, name: str
    ) -> Category | None:
        ...

    async def list(
        self, offset: int = 0, limit: int = 20
    ) -> list[Category]:
        ...

    async def update(self, category: Category) -> None:
        ...
