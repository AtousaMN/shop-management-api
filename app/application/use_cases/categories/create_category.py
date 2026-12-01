from app.application.interfaces.unit_of_work import UnitOfWork
from app.domain.entities.category import Category
from app.domain.exceptions.category import CategoryAlreadyExists


class CreateCategoryUseCase:

    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(
        self,
        name: str,
        description: str | None = None,
    ) -> Category:

        category = Category.create(
            name=name,
            description=description,
        )

        async with self.uow:
            existing = await self.uow.categories.get_by_name(
                category.name
            )

            if existing is not None:
                raise CategoryAlreadyExists(
                    "Category already exists."
                )

            await self.uow.categories.add(category)
            await self.uow.commit()

        return category
