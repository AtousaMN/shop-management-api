from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from app.domain.exceptions.category import (
    CategoryAlreadyExists,
    CategoryNotFound,
    InvalidCategoryName,
)


def register_exception_handlers(app: FastAPI) -> None:

    @app.exception_handler(CategoryNotFound)
    async def not_found_handler(
        request: Request,
        exc: CategoryNotFound,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=404,
            content={"detail": str(exc)},
        )

    @app.exception_handler(CategoryAlreadyExists)
    async def conflict_handler(
        request: Request,
        exc: CategoryAlreadyExists,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=409,
            content={"detail": str(exc)},
        )

    @app.exception_handler(InvalidCategoryName)
    async def validation_handler(
        request: Request,
        exc: InvalidCategoryName,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=422,
            content={"detail": str(exc)},
        )

    @app.exception_handler(IntegrityError)
    async def integrity_handler(
        request: Request,
        exc: IntegrityError,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=409,
            content={"detail": "Database constraint violation."},
        )
