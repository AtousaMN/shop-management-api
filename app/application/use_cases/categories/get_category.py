from uuid import UUID

from app.application.interfaces.unit_of_work import UnitOfWork
from app.domain.entities.category import Category
from app.domain.exceptions.category import CategoryNotFound


class GetCategoryUseCase:

    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, category_id: UUID) -> Category:
        async with self.uow:
            category = await self.uow.categories.get_by_id(
                category_id
            )

            if category is None:
                raise CategoryNotFound("Category not found.")

            return category
