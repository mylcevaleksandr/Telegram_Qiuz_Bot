from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram import types, F
from aiogram import Dispatcher
from utils.database import get_quiz_index, update_quiz_index, get_last_score
from resources.quiz_data import quiz_data
from handlers.quiz import get_question


async def right_answer(callback: types.CallbackQuery):
    await callback.bot.edit_message_reply_markup(
        chat_id=callback.from_user.id,
        message_id=callback.message.message_id,
        reply_markup=None,
    )

    current_question_index = await get_quiz_index(callback.from_user.id)
    current_score = await get_last_score(callback.from_user.id)
    current_score += 1
    await callback.message.answer("Верно!")

    current_question_index += 1
    await update_quiz_index(
        callback.from_user.id, current_question_index, current_score
    )

    if current_question_index < len(quiz_data):
        await get_question(callback.message, callback.from_user.id)
    else:
        builder = InlineKeyboardBuilder()
        builder.add(
            types.InlineKeyboardButton(text="Статистика", callback_data="stats")
        )
        builder.add(
            types.InlineKeyboardButton(text="Начать игру", callback_data="quiz")
        )
        builder.adjust(2)
        await callback.message.answer(
            f"Это был последний вопрос. Квиз завершен! {current_score} ответов верно из: {len(quiz_data)}",
            reply_markup=builder.as_markup(),
        )


async def wrong_answer(callback: types.CallbackQuery):
    await callback.bot.edit_message_reply_markup(
        chat_id=callback.from_user.id,
        message_id=callback.message.message_id,
        reply_markup=None,
    )

    current_question_index = await get_quiz_index(callback.from_user.id)
    current_score = await get_last_score(callback.from_user.id)
    correct_option = quiz_data[current_question_index]["correct_option"]
    correct_answer = quiz_data[current_question_index]["options"][correct_option]
    await callback.message.answer(f"Неправильно. Правильный ответ: {correct_answer}")

    current_question_index += 1
    await update_quiz_index(
        callback.from_user.id, current_question_index, current_score
    )

    if current_question_index < len(quiz_data):
        await get_question(callback.message, callback.from_user.id)
    else:
        builder = InlineKeyboardBuilder()
        builder.add(
            types.InlineKeyboardButton(text="Статистика", callback_data="stats")
        )
        builder.add(
            types.InlineKeyboardButton(text="Начать игру", callback_data="quiz")
        )
        builder.adjust(2)

        await callback.message.answer(
            f"Это был последний вопрос. Квиз завершен! {current_score} ответов верно из: {len(quiz_data)}",
            reply_markup=builder.as_markup(),
        )


def register_quiz_answers(dp: Dispatcher):
    dp.callback_query.register(right_answer, F.data == "right_answer")
    dp.callback_query.register(wrong_answer, F.data == "wrong_answer")
