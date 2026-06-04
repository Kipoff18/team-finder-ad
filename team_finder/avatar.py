import io
import random

from django.core.files.base import ContentFile
from PIL import Image, ImageDraw, ImageFont

from team_finder.constants import AVATAR_COLORS, AVATAR_IMAGE_SIZE


def generate_avatar_file(name: str) -> ContentFile:
    letter = name[0].upper() if name else "?"
    bg_color = random.choice(AVATAR_COLORS)
    size = AVATAR_IMAGE_SIZE
    image = Image.new("RGB", (size, size), bg_color)
    draw = ImageDraw.Draw(image)
    try:
        font = ImageFont.truetype("arial.ttf", 64)
    except OSError:
        font = ImageFont.load_default()
    bbox = draw.textbbox((0, 0), letter, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    position = ((size - text_width) / 2, (size - text_height) / 2 - 4)
    draw.text(position, letter, fill=(60, 60, 60), font=font)
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)
    return ContentFile(buffer.read(), name=f"avatar_{letter}.png")
