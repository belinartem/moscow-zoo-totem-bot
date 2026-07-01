from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from config import get_settings
from keyboards.keyboards import main_menu_keyboard, rating_keyboard, skip_comment_keyboard
from services.database import Database
from states import FeedbackState

router = Router(name="feedback")


@router.callback_query(F.data == "feedback")
async def ask_rating(callback: CallbackQuery, state: FSMContext) -> None:
    data = await state.get_data()
    result_animal = data.get("result_animal")
    await state.update_data(result_animal=result_animal)
    await callback.message.answer(
        "⭐ Оцени викторину от 1 до 5. Это поможет улучшить бота.",
        reply_markup=rating_keyboard(),
    )
    await callback.answer()


@router.callback_query(F.data.startswith("rating:"))
async def ask_comment(callback: CallbackQuery, state: FSMContext) -> None:
    rating = int(callback.data.split(":")[1])
    await state.set_state(FeedbackState.waiting_comment)
    await state.update_data(rating=rating)
    await callback.message.answer(
        "Спасибо! Теперь можешь оставить короткий комментарий: что понравилось или что стоит улучшить.",
        reply_markup=skip_comment_keyboard(),
    )
    await callback.answer("Оценка сохранена")


async def _save_feedback(callback_or_message: CallbackQuery | Message, state: FSMContext, comment: str | None) -> None:
    data = await state.get_data()
    rating = int(data.get("rating", 5))
    animal_key = data.get("result_animal")
    user = callback_or_message.from_user

    settings = get_settings()
    db = Database(settings.database_path)
    db.save_feedback(
        user_id=user.id,
        username=user.username,
        animal_key=animal_key,
        rating=rating,
        comment=comment,
    )
    await state.clear()


@router.callback_query(FeedbackState.waiting_comment, F.data == "skip_feedback_comment")
async def skip_comment(callback: CallbackQuery, state: FSMContext) -> None:
    await _save_feedback(callback, state, None)
    await callback.message.answer("Спасибо за оценку! 🐾", reply_markup=main_menu_keyboard())
    await callback.answer()


@router.message(FeedbackState.waiting_comment)
async def save_comment(message: Message, state: FSMContext) -> None:
    comment = (message.text or "").strip()
    await _save_feedback(message, state, comment)
    await message.answer("Спасибо за отзыв! 🐾", reply_markup=main_menu_keyboard())
