from aiogram import types, F
from aiogram.filters.command import Command
from aiogram import Dispatcher
from aiogram.utils.keyboard import InlineKeyboardBuilder

from utils.database import update_quiz_index, get_quiz_index
from resources.quiz_data import quiz_data


async def cmd_quiz(message: types.Message) -> None:
    """Запускает новый квиз по команде или сообщению."""
    await message.answer("Давайте начнем квиз!")
    await new_quiz(message)


async def start_quiz_callback(callback: types.CallbackQuery) -> None:
    """Запускает новый квиз по нажатию на inline кнопку."""
    user_id = callback.from_user.id
    # Сбрасываем прогресс квиза для пользователя
    await update_quiz_index(user_id, 0, 0)
    await callback.message.answer("Начинаем новую игру!")
    await get_question(callback.message, user_id)
    await callback.answer()  # Подтверждаем callback, чтобы убрать индикатор загрузки


async def new_quiz(message: types.Message) -> None:
    """Инициализирует прогресс квиза и отправляет первый вопрос."""
    user_id = message.from_user.id
    await update_quiz_index(user_id, 0, 0)
    await get_question(message, user_id)


async def get_question(message: types.Message, user_id: int) -> None:
    """Отправляет текущий вопрос квиза с inline кнопками."""
    current_question_index = await get_quiz_index(user_id)
    # Проверка на выход за пределы списка вопросов — если квиз завершён
    if current_question_index >= len(quiz_data):
        await message.answer("Квиз завершен.")
        return

    correct_index = quiz_data[current_question_index]["correct_option"]
    options = quiz_data[current_question_index]["options"]

    keyboard = generate_options_keyboard(options, options[correct_index])
    await message.answer(
        quiz_data[current_question_index]["question"], reply_markup=keyboard
    )


def generate_options_keyboard(
    answer_options: list[str], right_answer: str
) -> types.InlineKeyboardMarkup:
    """Генерирует inline клавиатуру с вариантами ответов."""
    builder = InlineKeyboardBuilder()
    for option in answer_options:
        builder.add(
            types.InlineKeyboardButton(
                text=option,
                callback_data=(
                    "right_answer" if option == right_answer else "wrong_answer"
                ),
            )
        )
    builder.adjust(1)  # Одна кнопка в ряд
    return builder.as_markup()


def register_quiz_handler(dp: Dispatcher) -> None:
    """Регистрирует обработчики команд и callback-запросов для квиза."""
    dp.message.register(cmd_quiz, Command("quiz"))
    dp.message.register(cmd_quiz, F.text == "Начать игру")
    dp.callback_query.register(start_quiz_callback, F.data == "quiz")
