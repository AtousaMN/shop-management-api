from uuid import UUID

from app.application.interfaces.unit_of_work import UnitOfWork
from app.domain.entities.category import Category
from app.domain.exceptions.category import (
    CategoryAlreadyExists,
    CategoryNotFound,
)


class UpdateCategoryUseCase:

    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(
        self,
        category_id: UUID,
        name: str,
        description: str | None,
    ) -> Category:

        async with self.uow:
            category = await self.uow.categories.get_by_id(
                category_id
            )

            if category is None:
                raise CategoryNotFound("Category not found.")

            category.rename(name)

            existing = await self.uow.categories.get_by_name(
                category.name
            )

            if existing and existing.id != category_id:
                raise CategoryAlreadyExists(
                    "Category already exists."
                )

            category.change_description(description)

            await self.uow.categories.update(category)
            await self.uow.commit()

            return category
