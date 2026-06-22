from fastapi import APIRouter

from .users import router as users_router
from .transactions import router as transactions_router

v1_router = APIRouter(prefix="/api/v1")
v1_router.include_router(users_router)
v1_router.include_router(transactions_router)
