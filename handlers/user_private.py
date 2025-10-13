from aiogram import F, types, Router
from aiogram.filters import Command, CommandStart, or_f

from keyboard.inline import get_callback_btns
from keyboard.reply import get_kb
from iohttp_weather.aio_weather import city_weather, geolocation_weather
from aiogram.types import ReplyKeyboardRemove
user_private_router = Router()




@user_private_router.message(CommandStart())
async def start_weather_bot(message: types.Message):
    await message.answer(
        'Привет! Я бот который поможет тебе определить погоду на сегодня',
        reply_markup=get_callback_btns(
            btns={
                "📍 Определить по геолокации": "ask_location",
                "🏙 Ввести город вручную": "city"
            },
            sizes=(1, 1)  # каждая кнопка в отдельной строке

        )
    )


@user_private_router.callback_query(F.data == "ask_location")
async def ask_location(callback: types.CallbackQuery):
    await callback.message.answer(
        "Отправь мне свою геолокацию 📍",
        reply_markup=get_kb()
    )

@user_private_router.message(F.location)
@user_private_router.message(Command('geolocation'))
async def loc_weather(message: types.Message):
    location = message.location
    latitude = location.latitude
    longitude = location.longitude
    weath_loc = await geolocation_weather(latitude=latitude, longitude=longitude)
    await message.answer(weath_loc, reply_markup=ReplyKeyboardRemove())




@user_private_router.callback_query(F.data == "city")
async def city_func_start(callback: types.CallbackQuery):
    await callback.message.answer('напишите свой город: ', reply_markup=None)
    

@user_private_router.message(F.text)
async def city_func(message: types.Message):

    city = message.text.strip().lower()
    weath = await city_weather(city)
    await message.answer(weath)


