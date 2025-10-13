from aiogram.types import KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder


keyboard_1 = ReplyKeyboardBuilder()

keyboard_1.add(
    KeyboardButton(text='Геолокация🗺️', request_location=True),
)
keyboard_1.adjust(1)