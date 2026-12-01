from app.application.interfaces.unit_of_work import UnitOfWork
from app.domain.entities.category import Category


class ListCategoriesUseCase:

    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(
        self, offset: int = 0, limit: int = 20
    ) -> list[Category]:

        async with self.uow:
            return await self.uow.categories.list(
                offset=offset,
                limit=limit,
            )
