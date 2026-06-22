from aiogram import Router

from .start import router as start_router
from .transactions import router as transactions_router
from .info import router as info_router

main_router = Router()
main_router.include_router(start_router)
main_router.include_router(transactions_router)
main_router.include_router(info_router)

__all__ = ["main_router"]
