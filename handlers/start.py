from aiogram import types
from aiogram.filters.command import Command
from aiogram import Dispatcher
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


async def cmd_start(message: types.Message):
    # Create a reply keyboard with one button "Начать игру"
    keyboard = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Начать игру")]],
        resize_keyboard=True,
        one_time_keyboard=True,
    )
    # Прикрепляем кнопки к сообщению
    await message.answer("Привет! Я бот для проведения квиза.", reply_markup=keyboard)


def register_start_handler(dp: Dispatcher):
    dp.message.register(cmd_start, Command("start"))
