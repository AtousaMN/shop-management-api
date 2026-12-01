from fastapi import APIRouter

from app.presentation.api.v1.routers import (
    health,
    categories,
)


api_router = APIRouter(prefix="/api/v1")

api_router.include_router(health.router)
api_router.include_router(categories.router)
