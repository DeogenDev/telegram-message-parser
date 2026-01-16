"""Меню"""

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

menu_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Скачать базу", callback_data="download_base"),
        ]
    ]
)
