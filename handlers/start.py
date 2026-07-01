from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from data.animals import ADOPTION_TEXT
from keyboards.keyboards import adoption_keyboard, main_menu_keyboard

router = Router(name="start")

WELCOME_TEXT = (
    "Привет! 👋\n\n"
    "Я помогу узнать твоё тотемное животное из Московского зоопарка. "
    "Викторина короткая: всего несколько вопросов, немного юмора и реальные особенности животных.\n\n"
    "В конце ты получишь результат, сможешь поделиться им и узнать, как работает программа опеки «Клуб друзей»."
)

HELP_TEXT = (
    "Как пользоваться ботом:\n\n"
    "1. Нажми «Начать викторину».\n"
    "2. Выбирай варианты ответов, которые больше всего похожи на тебя.\n"
    "3. Получи своё тотемное животное.\n"
    "4. Поделись результатом, оставь отзыв или свяжись с сотрудником зоопарка.\n\n"
    "Бот не запрашивает лишние персональные данные. Контакт нужно оставить только в том случае, "
    "если ты сам хочешь получить дополнительную информацию об опеке."
)


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(WELCOME_TEXT, reply_markup=main_menu_keyboard())


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(HELP_TEXT, reply_markup=main_menu_keyboard())


@router.callback_query(F.data == "to_start")
async def callback_to_start(callback: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await callback.message.answer(WELCOME_TEXT, reply_markup=main_menu_keyboard())
    await callback.answer()


@router.callback_query(F.data == "help")
async def callback_help(callback: CallbackQuery) -> None:
    await callback.message.answer(HELP_TEXT, reply_markup=main_menu_keyboard())
    await callback.answer()


@router.callback_query(F.data == "learn_more")
async def callback_learn_more(callback: CallbackQuery) -> None:
    await callback.message.answer(
        "🌿 <b>О программе опеки</b>\n\n" + ADOPTION_TEXT,
        reply_markup=adoption_keyboard(),
    )
    await callback.answer()
