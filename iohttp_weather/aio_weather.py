import os

import aiohttp
import asyncio

from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())

env_token = os.getenv('API_TOKEN')

async def city_weather(city: str):

    params = {'q': f'{city}', 'appid': f'{env_token}', 'units': 'metric', 'lang': 'ru'}
    async with aiohttp.ClientSession() as session:
        async with session.get('https://api.openweathermap.org/data/2.5/weather', params=params) as response:
            data = await response.json()
            
            if response.status > 300:
                return f"⚠️Город'{city} не найден, напишите другой"

            main = data["main"]
            main = data["main"]
            weather = data["weather"][0]
            temp = main["temp"]
            feels_like = main["feels_like"]
            humidity = main["humidity"]
            description = weather["description"].capitalize()
    
    return (
                    f"🌤 Погода в {city.capitalize()}:\n"
                    f"📋 {description}\n"
                    f"🌡 Температура: {temp}°C\n"
                    f"🤔 Ощущается как: {feels_like}°C\n"
                    f"💧 Влажность: {humidity}%"
                )


async def geolocation_weather(latitude: float, longitude: float):
    params = {'lat': f'{latitude}','lon': f'{longitude}', 'appid': f'{env_token}', 'units': 'metric', 'lang': 'ru'}
    async with aiohttp.ClientSession() as session:
        async with session.get("https://api.openweathermap.org/data/2.5/weather", params=params) as response:

            data = await response.json()

            if response.status >= 300:
                return f"⚠️ Произошла ошибка! Попробуйте еще раз"

            city = data.get('name', 'Неизвестно')
            main = data["main"]
            weather = data["weather"][0]
            temp = main["temp"]
            feels_like = main["feels_like"]
            humidity = main["humidity"]
            description = weather["description"].capitalize()
    
    return (
                    f"🌤 Погода в {city.capitalize()}:\n"
                    f"📋 {description}\n"
                    f"🌡 Температура: {temp}°C\n"
                    f"🤔 Ощущается как: {feels_like}°C\n"
                    f"💧 Влажность: {humidity}%"
                )