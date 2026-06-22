from fastapi import APIRouter

from .users import router as users_router
from .transactions import router as transactions_router
from .goals import router as goals_router
from .budgets import router as budgets_router
from .income import router as income_router

v1_router = APIRouter(prefix="/api/v1")
v1_router.include_router(users_router)
v1_router.include_router(transactions_router)
v1_router.include_router(goals_router)
v1_router.include_router(budgets_router)
v1_router.include_router(income_router)
