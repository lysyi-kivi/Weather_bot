from aiogram import F, types, Router
from aiogram.filters import Command, CommandStart, or_f

from keyboard import reply

from iohttp_weather.aio_weather import city_weather, geolocation_weather

user_private_router = Router()




@user_private_router.message(CommandStart())
async def start_weather_bot(message: types.Message):
    await message.answer(
        'Привет! Я бот который поможет тебе определить погоду на сегодня',
        reply_markup=reply.keyboard_1.as_markup(
            resize_keyboard=True,
            input_field_placeholder='Выберите один из вариантов: '
        )
    )



@user_private_router.message(F.location)
@user_private_router.message(Command('geolocation'))
async def loc_weather(message: types.Message):
    location = message.location
    latitude = location.latitude
    longitude = location.longitude
    weath_loc = await geolocation_weather(latitude=latitude, longitude=longitude)
    await message.answer(weath_loc, reply_markup=types.ReplyKeyboardRemove())






@user_private_router.message(F.text == 'Город🏛️')
@user_private_router.message(Command('city'))
async def city_func_start(message: types.message):
    await message.answer('напишите свой город: ', reply_markup=types.ReplyKeyboardRemove())

@user_private_router.message(F.text)
async def city_func(message: types.Message):

    city = message.text.strip().lower()
    weath = await city_weather(city)
    await message.answer(weath)


