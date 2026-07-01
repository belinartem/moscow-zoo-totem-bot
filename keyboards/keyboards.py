from urllib.parse import quote

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from data.animals import ADOPTION_URL, WAITING_GUARDIANSHIP_URL
from data.questions import QUESTIONS


def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🐾 Начать викторину", callback_data="start_quiz")],
            [InlineKeyboardButton(text="ℹ️ Что такое опека?", callback_data="learn_more")],
            [InlineKeyboardButton(text="❓ Помощь", callback_data="help")],
        ]
    )


def quiz_keyboard(question_index: int) -> InlineKeyboardMarkup:
    question = QUESTIONS[question_index]
    buttons = [
        [InlineKeyboardButton(text=answer["text"], callback_data=f"answer:{question_index}:{answer_index}")]
        for answer_index, answer in enumerate(question["answers"])
    ]
    buttons.append([InlineKeyboardButton(text="↩️ В начало", callback_data="to_start")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def result_keyboard(bot_username: str, animal_name: str) -> InlineKeyboardMarkup:
    if bot_username:
        share_url = (
            "https://t.me/share/url?"
            f"url={quote(f'https://t.me/{bot_username}')}&"
            f"text={quote(f'Моё тотемное животное в Московском зоопарке — {animal_name}!') }"
        )
    else:
        share_url = "https://t.me/share/url?text=" + quote(
            f"Моё тотемное животное в Московском зоопарке — {animal_name}!"
        )

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🌿 Узнать про опеку", callback_data="learn_more")],
            [InlineKeyboardButton(text="📲 Поделиться результатом", url=share_url)],
            [InlineKeyboardButton(text="💬 Связаться с сотрудником", callback_data="contact")],
            [InlineKeyboardButton(text="⭐ Оставить отзыв", callback_data="feedback")],
            [InlineKeyboardButton(text="🔁 Попробовать ещё раз", callback_data="start_quiz")],
        ]
    )


def adoption_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="О программе опеки", url=ADOPTION_URL)],
            [InlineKeyboardButton(text="Животные, которые ждут опекуна", url=WAITING_GUARDIANSHIP_URL)],
            [InlineKeyboardButton(text="🐾 Пройти викторину", callback_data="start_quiz")],
        ]
    )


def rating_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="1", callback_data="rating:1"), InlineKeyboardButton(text="2", callback_data="rating:2"), InlineKeyboardButton(text="3", callback_data="rating:3"), InlineKeyboardButton(text="4", callback_data="rating:4"), InlineKeyboardButton(text="5", callback_data="rating:5")],
            [InlineKeyboardButton(text="Отмена", callback_data="to_start")],
        ]
    )


def skip_comment_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Пропустить комментарий", callback_data="skip_feedback_comment")],
            [InlineKeyboardButton(text="↩️ В начало", callback_data="to_start")],
        ]
    )


def cancel_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="↩️ В начало", callback_data="to_start")]]
    )
