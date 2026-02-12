from aiogram import types, F
from aiogram.filters.command import Command
from utils.database import get_last_score
from resources.quiz_data import quiz_data

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


async def cmd_stats(message: types.Message):
    user_id = message.from_user.id
    score = await get_last_score(user_id)
    total_questions = len(quiz_data)

    # Create a reply keyboard with one button "Начать игру"
    keyboard = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Начать игру")]],
        resize_keyboard=True,
        one_time_keyboard=True,
    )

    await message.answer(
        f"Последний результат: {score} верных из {total_questions} вопросов.",
        reply_markup=keyboard,
    )


async def stats_callback_handler(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    score = await get_last_score(user_id)
    total_questions = len(quiz_data)

    keyboard = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Начать игру")]],
        resize_keyboard=True,
        one_time_keyboard=True,
    )

    await callback.message.answer(
        f"Последний результат: {score} верных из {total_questions} вопросов.",
        reply_markup=keyboard,
    )
    await callback.answer()


def register_stats_handler(dp):
    dp.message.register(cmd_stats, Command("stats"))
    dp.callback_query.register(stats_callback_handler, lambda c: c.data == "stats")
