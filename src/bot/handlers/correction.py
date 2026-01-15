"""Хендлер для коррекции сравнивани."""

from src.shared import conf

from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import CallbackQuery


router = Router()


@router.callback_query(F.data == "good")
async def good_correction(callback: CallbackQuery) -> None:
    await callback.message.delete_reply_markup()
    await callback.message.bot.send_message(
        chat_id=conf.bot.forward_channel_id, text=callback.message.text
    )


@router.callback_query(F.data == "bad")
async def bad_correction(messcallbackage: CallbackQuery) -> None:
    pass
