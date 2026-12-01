from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query, Response, status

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
from app.presentation.dependencies.category import (
    get_create_category_use_case,
    get_get_category_use_case,
    get_list_categories_use_case,
    get_update_category_use_case,
    get_deactivate_category_use_case,
)
from app.presentation.schemas.category import (
    CategoryCreate,
    CategoryUpdate,
    CategoryResponse,
)


router = APIRouter(
    prefix="/categories",
    tags=["Categories"],
)


@router.post(
    "",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_category(
    payload: CategoryCreate,
    use_case: Annotated[
        CreateCategoryUseCase,
        Depends(get_create_category_use_case),
    ],
) -> CategoryResponse:

    category = await use_case.execute(
        name=payload.name,
        description=payload.description,
    )

    return CategoryResponse.model_validate(category)


@router.get("", response_model=list[CategoryResponse])
async def list_categories(
    use_case: Annotated[
        ListCategoriesUseCase,
        Depends(get_list_categories_use_case),
    ],
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
) -> list[CategoryResponse]:

    categories = await use_case.execute(offset, limit)

    return [
        CategoryResponse.model_validate(category)
        for category in categories
    ]


@router.get("/{category_id}", response_model=CategoryResponse)
async def get_category(
    category_id: UUID,
    use_case: Annotated[
        GetCategoryUseCase,
        Depends(get_get_category_use_case),
    ],
) -> CategoryResponse:

    category = await use_case.execute(category_id)

    return CategoryResponse.model_validate(category)


@router.put("/{category_id}", response_model=CategoryResponse)
async def update_category(
    category_id: UUID,
    payload: CategoryUpdate,
    use_case: Annotated[
        UpdateCategoryUseCase,
        Depends(get_update_category_use_case),
    ],
) -> CategoryResponse:

    category = await use_case.execute(
        category_id=category_id,
        name=payload.name,
        description=payload.description,
    )

    return CategoryResponse.model_validate(category)


@router.delete(
    "/{category_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def deactivate_category(
    category_id: UUID,
    use_case: Annotated[
        DeactivateCategoryUseCase,
        Depends(get_deactivate_category_use_case),
    ],
) -> Response:

    await use_case.execute(category_id)

    return Response(status_code=status.HTTP_204_NO_CONTENT)
