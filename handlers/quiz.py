from pathlib import Path

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, FSInputFile

from config import BASE_DIR, get_settings
from data.animals import ADOPTION_TEXT, ANIMALS
from data.questions import QUESTIONS
from keyboards.keyboards import quiz_keyboard, result_keyboard
from services.database import Database
from services.image_card import create_result_card
from services.scoring import add_scores, calculate_result, get_empty_scores
from states import QuizState

router = Router(name="quiz")


def _question_text(question_index: int) -> str:
    question_number = question_index + 1
    total = len(QUESTIONS)
    return f"<b>Вопрос {question_number}/{total}</b>\n\n{QUESTIONS[question_index]['text']}"


async def _send_question(callback: CallbackQuery, question_index: int) -> None:
    await callback.message.answer(
        _question_text(question_index),
        reply_markup=quiz_keyboard(question_index),
    )


@router.callback_query(F.data == "start_quiz")
async def start_quiz(callback: CallbackQuery, state: FSMContext) -> None:
    await state.set_state(QuizState.active)
    await state.update_data(question_index=0, scores=get_empty_scores(), result_animal=None)
    await callback.message.answer(
        "Отлично, начинаем 🐾\n\n"
        "Отвечай честно и не пытайся угадать результат. Тут нет правильных или неправильных ответов."
    )
    await _send_question(callback, 0)
    await callback.answer()


@router.callback_query(QuizState.active, F.data.startswith("answer:"))
async def process_answer(callback: CallbackQuery, state: FSMContext) -> None:
    _, question_index_raw, answer_index_raw = callback.data.split(":")
    question_index = int(question_index_raw)
    answer_index = int(answer_index_raw)

    if question_index >= len(QUESTIONS):
        await callback.answer("Этот вопрос уже неактуален. Начни викторину заново.", show_alert=True)
        return

    data = await state.get_data()
    current_index = data.get("question_index", 0)
    if question_index != current_index:
        await callback.answer("Кажется, ты нажал старую кнопку. Ответь на последний вопрос ниже.", show_alert=True)
        return

    answer = QUESTIONS[question_index]["answers"][answer_index]
    scores = add_scores(data.get("scores", get_empty_scores()), answer["scores"])
    next_index = question_index + 1

    if next_index < len(QUESTIONS):
        await state.update_data(question_index=next_index, scores=scores)
        await callback.answer("Ответ принят")
        await _send_question(callback, next_index)
        return

    animal_key = calculate_result(scores)
    await state.update_data(result_animal=animal_key, scores=scores)
    await state.set_state(None)

    settings = get_settings()
    db = Database(settings.database_path)
    db.save_quiz_result(
        user_id=callback.from_user.id,
        username=callback.from_user.username,
        full_name=callback.from_user.full_name,
        animal_key=animal_key,
        scores=scores,
    )

    animal = ANIMALS[animal_key]
    result_text = (
        f"<b>Твоё тотемное животное — {animal['name']}!</b>\n\n"
        f"<i>{animal['short']}</i>\n\n"
        f"{animal['description']}\n\n"
        f"<b>Факт:</b> {animal['fact']}\n\n"
        f"🌿 {ADOPTION_TEXT}"
    )

    image_path = BASE_DIR / animal["image"]
    if Path(image_path).exists():
        photo = FSInputFile(image_path)
    else:
        generated_card = create_result_card(
            callback.from_user.id,
            animal["name"],
            animal["title"],
            animal["short"],
        )
        photo = FSInputFile(generated_card)

    await callback.message.answer_photo(
        photo=photo,
        caption=result_text,
        reply_markup=result_keyboard(settings.bot_username, animal["name"]),
    )
    await callback.answer("Готово! Вот твой результат 🐾")
