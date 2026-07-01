from dataclasses import dataclass
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


@dataclass(frozen=True)
class Settings:
    bot_token: str
    admin_id: int | None
    bot_username: str
    database_path: Path
    log_level: str


def _read_admin_id() -> int | None:
    raw_value = os.getenv("ADMIN_ID", "").strip()
    if not raw_value:
        return None
    try:
        return int(raw_value)
    except ValueError:
        return None


def get_settings() -> Settings:
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError(
            "Не найден BOT_TOKEN. Создайте .env по примеру .env.example и добавьте токен от BotFather."
        )

    return Settings(
        bot_token=token,
        admin_id=_read_admin_id(),
        bot_username=os.getenv("BOT_USERNAME", "").strip().lstrip("@"),
        database_path=BASE_DIR / "zoo_bot.sqlite3",
        log_level=os.getenv("LOG_LEVEL", "INFO").strip().upper(),
    )
