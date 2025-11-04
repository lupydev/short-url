from .router.short_url import router

from fastapi import APIRouter

api_router = APIRouter()
api_router.include_router(router, prefix="/url", tags=["short_url"])
