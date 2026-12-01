from uuid import UUID

from app.application.interfaces.unit_of_work import UnitOfWork
from app.domain.exceptions.category import CategoryNotFound


class DeactivateCategoryUseCase:

    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, category_id: UUID) -> None:

        async with self.uow:
            category = await self.uow.categories.get_by_id(
                category_id
            )

            if category is None:
                raise CategoryNotFound("Category not found.")

            category.deactivate()

            await self.uow.categories.update(category)
            await self.uow.commit()
