from aiogram.types import BotCommand

user_pr_cmd = [
    BotCommand(command='start', description='запуск бота'),
    BotCommand(command='geolocation', description='погода по геолокации'),
    BotCommand(command='city', description='погода по городу'),
]