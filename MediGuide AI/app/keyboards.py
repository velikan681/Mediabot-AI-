from __future__ import annotations

from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


MAIN_KEYBOARD = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🩺 Описать симптомы"),
            KeyboardButton(text="❓ Помощь"),
        ],
        [
            KeyboardButton(text="🔒 Приватность"),
            KeyboardButton(text="🗑 Очистить историю"),
        ],
    ],
    resize_keyboard=True,
    input_field_placeholder="Напишите вопрос о здоровье или опишите симптомы...",
)

