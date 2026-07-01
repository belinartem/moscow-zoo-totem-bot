from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from config import get_settings
from data.animals import ANIMALS
from keyboards.keyboards import cancel_keyboard, main_menu_keyboard
from services.database import Database
from states import ContactState

router = Router(name="contact")


@router.callback_query(F.data == "contact")
async def ask_contact(callback: CallbackQuery, state: FSMContext) -> None:
    data = await state.get_data()
    result_animal = data.get("result_animal")
    await state.set_state(ContactState.waiting_contact)
    await state.update_data(result_animal=result_animal)
    await callback.message.answer(
        "💬 Оставь контакт для связи: Telegram, email или телефон.\n\n"
        "Для демонстрации проекта можно указать тестовые данные. "
        "Бот передаст сотруднику твой контакт и результат викторины, чтобы он понимал контекст обращения.",
        reply_markup=cancel_keyboard(),
    )
    await callback.answer()


@router.message(ContactState.waiting_contact)
async def save_contact(message: Message, state: FSMContext) -> None:
    contact = (message.text or "").strip()
    if len(contact) < 3:
        await message.answer("Похоже, контакт слишком короткий. Напиши Telegram, email или телефон.")
        return

    data = await state.get_data()
    animal_key = data.get("result_animal")
    settings = get_settings()
    db = Database(settings.database_path)
    db.save_contact_request(
        user_id=message.from_user.id,
        username=message.from_user.username,
        full_name=message.from_user.full_name,
        animal_key=animal_key,
        contact=contact,
    )

    animal_name = ANIMALS.get(animal_key, {}).get("name", "не указан")

    if settings.admin_id:
        admin_text = (
            "Новая заявка на связь 🐾\n\n"
            f"Пользователь: {message.from_user.full_name}\n"
            f"Username: @{message.from_user.username if message.from_user.username else 'не указан'}\n"
            f"ID: {message.from_user.id}\n"
            f"Результат викторины: {animal_name}\n"
            f"Контакт: {contact}"
        )
        await message.bot.send_message(settings.admin_id, admin_text)

    await state.clear()
    await message.answer(
        "Спасибо! Заявка сохранена. Сотрудник сможет связаться с тобой и подробнее рассказать об опеке.",
        reply_markup=main_menu_keyboard(),
    )
