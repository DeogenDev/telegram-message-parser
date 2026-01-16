"""Хендлер для коррекции сравнивани."""

from src.shared import conf

from aiogram import Router, F
from aiogram.types import CallbackQuery
from src.utils import Similarity


router = Router()


@router.callback_query(F.data == "good")
async def good_correction(
    callback: CallbackQuery, similarity_client: Similarity
) -> None:
    print("Good correction")
    similarity_client.add_to_storage(callback.message.text)
    await callback.message.delete_reply_markup()
    await callback.message.bot.send_message(
        chat_id=conf.bot.forward_channel_id, text=callback.message.text
    )


@router.callback_query(F.data == "bad")
async def bad_correction(callback: CallbackQuery) -> None:
    await callback.message.delete_reply_markup()
