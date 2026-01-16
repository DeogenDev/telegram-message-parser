"""Меню бота"""

from datetime import datetime

from aiogram import Router, F
from aiogram.filters.command import Command
from aiogram.types import Message, CallbackQuery, FSInputFile

from src.bot.keyboards import menu_keyboard


router = Router()


@router.message(Command("menu"))
async def menu(message: Message) -> None:
    await message.answer("Меню", reply_markup=menu_keyboard)


@router.callback_query(F.data == "download_base")
async def download_base(callback: CallbackQuery) -> None:
    file = FSInputFile("storage/python.h5")
    await callback.message.answer_document(file, caption="date: " + str(datetime.now()))
