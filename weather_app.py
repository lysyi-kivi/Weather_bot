import asyncio
import os

from aiogram import Bot, Dispatcher, types

from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())

from commands.bot_cmd import user_pr_cmd
from handlers.user_private import user_private_router

ALLOWED_UPDATES = ['message, edited_message, location']


weather_bot = Bot(token=os.getenv('TOKEN'))

DP = Dispatcher()

DP.include_router(user_private_router)


async def main():
    await weather_bot.delete_webhook(drop_pending_updates=True)
    await weather_bot.delete_my_commands(scope=types.BotCommandScopeAllPrivateChats())
    # await weather_bot.set_my_commands(commands=user_pr_cmd, scope=types.BotCommandScopeAllPrivateChats())
    await DP.start_polling(weather_bot, allowed_updates=ALLOWED_UPDATES)

asyncio.run(main())