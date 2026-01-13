"""Хендлер для коррекции сравнивани."""

from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message


router = Router()


@router.message()
async def correction(message: Message):
    await message.answer("Коррекция")
