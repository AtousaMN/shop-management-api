from fastapi import FastAPI

from app.core.config import settings
from app.presentation.api.v1.router import api_router
from app.presentation.exception_handlers import (
    register_exception_handlers,
)


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.debug,
    )

    app.include_router(api_router)

    register_exception_handlers(app)

    return app


app = create_app()
