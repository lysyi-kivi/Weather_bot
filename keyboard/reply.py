from aiogram.types import KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder

def get_kb():
    keyboard_1 = ReplyKeyboardBuilder()

    keyboard_1.add(
        KeyboardButton(text='Геолокация🗺️', request_location=True),
    )
    return keyboard_1.adjust(1).as_markup(resize_keyboard=True, input_field_placeholder="передайте вашу геолокацию", one_time_keyboard=True)