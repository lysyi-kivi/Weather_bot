from aiogram import F, types, Router
from aiogram.filters import Command, CommandStart, or_f

from keyboard.inline import get_callback_btns
from keyboard.reply import keyboard_1
from iohttp_weather.aio_weather import city_weather, geolocation_weather

user_private_router = Router()




@user_private_router.message(CommandStart())
async def start_weather_bot(message: types.Message):
    await message.answer(
        'Привет! Я бот который поможет тебе определить погоду на сегодня',
        reply_markup=get_callback_btns(
            btns={
                "📍 Определить по геолокации": "geolocation",
                "🏙 Ввести город вручную": "city"
            },
            sizes=(2,)  # каждая кнопка в отдельной строке

        )
    )


@user_private_router.callback_query(F.data == "geolocation")
async def ask_location(callback: types.CallbackQuery):
    await callback.message.answer(
        "Отправь мне свою геолокацию 📍",
        reply_markup=keyboard_1()  # тут reply-клавиатура с request_location=True
    )

@user_private_router.message(F.location)
@user_private_router.message(Command('geolocation'))
async def loc_weather(message: types.Message):
    location = message.location
    latitude = location.latitude
    longitude = location.longitude
    weath_loc = await geolocation_weather(latitude=latitude, longitude=longitude)
    await message.answer(weath_loc, reply_markup=types.ReplyKeyboardRemove())




@user_private_router.callback_query(F.data == "city")
@user_private_router.message(Command('city'))
async def city_func_start(message: types.message):
    await message.answer('напишите свой город: ', reply_markup=types.ReplyKeyboardRemove())

@user_private_router.message(F.text)
async def city_func(message: types.Message):

    city = message.text.strip().lower()
    weath = await city_weather(city)
    await message.answer(weath)


