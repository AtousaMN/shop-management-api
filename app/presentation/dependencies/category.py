from app.application.use_cases.categories.create_category import (
    CreateCategoryUseCase,
)
from app.application.use_cases.categories.get_category import (
    GetCategoryUseCase,
)
from app.application.use_cases.categories.list_categories import (
    ListCategoriesUseCase,
)
from app.application.use_cases.categories.update_category import (
    UpdateCategoryUseCase,
)
from app.application.use_cases.categories.deactivate_category import (
    DeactivateCategoryUseCase,
)
from app.infrastructure.database.unit_of_work import (
    SQLAlchemyUnitOfWork,
)


def get_create_category_use_case() -> CreateCategoryUseCase:
    return CreateCategoryUseCase(SQLAlchemyUnitOfWork())


def get_get_category_use_case() -> GetCategoryUseCase:
    return GetCategoryUseCase(SQLAlchemyUnitOfWork())


def get_list_categories_use_case() -> ListCategoriesUseCase:
    return ListCategoriesUseCase(SQLAlchemyUnitOfWork())


def get_update_category_use_case() -> UpdateCategoryUseCase:
    return UpdateCategoryUseCase(SQLAlchemyUnitOfWork())


def get_deactivate_category_use_case() -> DeactivateCategoryUseCase:
    return DeactivateCategoryUseCase(SQLAlchemyUnitOfWork())
