from aiogram.fsm.state import State, StatesGroup


class QuizState(StatesGroup):
    active = State()


class ContactState(StatesGroup):
    waiting_contact = State()


class FeedbackState(StatesGroup):
    waiting_comment = State()
