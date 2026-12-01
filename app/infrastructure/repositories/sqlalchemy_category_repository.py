from uuid import UUID

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.category import Category
from app.domain.exceptions.category import CategoryNotFound
from app.infrastructure.database.models.category import CategoryModel
from app.infrastructure.mappers.category_mapper import CategoryMapper


class SQLAlchemyCategoryRepository:

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def add(self, category: Category) -> None:
        model = CategoryMapper.to_model(category)
        self.session.add(model)

    async def get_by_id(
        self, category_id: UUID
    ) -> Category | None:
        model = await self.session.get(
            CategoryModel, category_id
        )

        return CategoryMapper.to_domain(model) if model else None

    async def get_by_name(
        self, name: str
    ) -> Category | None:
        stmt = select(CategoryModel).where(
            CategoryModel.name == name
        )

        result = await self.session.execute(stmt)
        model = result.scalar_one_or_none()

        return CategoryMapper.to_domain(model) if model else None

    async def list(
        self, offset: int = 0, limit: int = 20
    ) -> list[Category]:
        stmt = (
            select(CategoryModel)
            .order_by(CategoryModel.created_at, CategoryModel.id)
            .offset(offset)
            .limit(limit)
        )

        result = await self.session.scalars(stmt)

        return [
            CategoryMapper.to_domain(model)
            for model in result.all()
        ]

    async def update(self, category: Category) -> None:
        stmt = (
            update(CategoryModel)
            .where(CategoryModel.id == category.id)
            .values(
                name=category.name,
                description=category.description,
                is_active=category.is_active,
            )
            .returning(CategoryModel.id)
        )

        result = await self.session.execute(stmt)

        if result.scalar_one_or_none() is None:
            raise CategoryNotFound("Category not found.")
