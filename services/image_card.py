from pathlib import Path
from textwrap import wrap

from PIL import Image, ImageDraw, ImageFont

from config import BASE_DIR

CARD_DIR = BASE_DIR / "generated_cards"
CARD_DIR.mkdir(exist_ok=True)


def _load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    possible_fonts = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/System/Library/Fonts/Arial.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for font_path in possible_fonts:
        if Path(font_path).exists():
            return ImageFont.truetype(font_path, size=size)
    return ImageFont.load_default()


def create_result_card(user_id: int, animal_name: str, animal_title: str, short_text: str) -> Path:
    """Создаёт простую карточку результата, если локальной фотографии животного нет.

    В реальном проекте лучше заменить файлы в папке images/ на официальные или согласованные
    фотографии животных. Карточка нужна, чтобы бот не падал и всегда мог отправить изображение.
    """
    width, height = 1200, 1200
    image = Image.new("RGB", (width, height), color=(248, 244, 235))
    draw = ImageDraw.Draw(image)

    title_font = _load_font(58)
    subtitle_font = _load_font(40)
    body_font = _load_font(34)
    small_font = _load_font(28)

    draw.rounded_rectangle((70, 70, width - 70, height - 70), radius=42, outline=(80, 80, 80), width=4)
    draw.text((110, 130), "Твоё тотемное животное", fill=(35, 35, 35), font=subtitle_font)
    draw.text((110, 220), animal_name, fill=(20, 20, 20), font=title_font)
    draw.text((110, 305), animal_title, fill=(75, 75, 75), font=subtitle_font)

    y = 430
    for line in wrap(short_text, width=42):
        draw.text((110, y), line, fill=(40, 40, 40), font=body_font)
        y += 50

    draw.line((110, 860, width - 110, 860), fill=(120, 120, 120), width=2)
    draw.text((110, 910), "Московский зоопарк • Клуб друзей", fill=(45, 45, 45), font=small_font)
    draw.text((110, 955), "Возьми животное под опеку", fill=(45, 45, 45), font=small_font)

    result_path = CARD_DIR / f"result_{user_id}_{animal_name.lower()}.png"
    image.save(result_path)
    return result_path
