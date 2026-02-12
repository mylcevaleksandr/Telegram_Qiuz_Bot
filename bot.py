import asyncio
import logging
import nest_asyncio

from aiogram import Bot, Dispatcher
from config import API_TOKEN
from handlers.start import register_start_handler
from handlers.quiz import register_quiz_handler
from handlers.answers import register_quiz_answers
from handlers.stats import register_stats_handler
from utils.database import create_table

nest_asyncio.apply()

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


def register_handlers():
    register_start_handler(dp)
    register_quiz_handler(dp)
    register_quiz_answers(dp)
    register_stats_handler(dp)


async def main():
    await create_table()
    register_handlers()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
