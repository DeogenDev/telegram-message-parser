"""Клавиатура коррекции."""

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

correction_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Хорошо", callback_data="good"),
            InlineKeyboardButton(text="Плохо", callback_data="bad"),
        ]
    ]
)
