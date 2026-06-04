import random

from users.models import User


def generate_unique_phone():
    while True:
        phone = f"+7{random.randint(9000000000, 9999999999)}"
        if not User.objects.filter(phone=phone).exists():
            return phone
