"""Хендлеры бота."""

from .correction import router as correction_router
from .menu import router as menu_router

__all__ = (
    "correction_router",
    "menu_router",
)
