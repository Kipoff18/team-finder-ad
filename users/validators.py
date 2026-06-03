import re

from django.core.exceptions import ValidationError
from django.core.validators import URLValidator

PHONE_PATTERN = re.compile(r"^(8\d{10}|\+7\d{10})$")
GITHUB_HOSTS = ("github.com", "www.github.com")


def validate_phone(value):
    if not PHONE_PATTERN.match(value):
        raise ValidationError(
            "Номер телефона должен быть в формате 8XXXXXXXXXX или +7XXXXXXXXXX."
        )


def normalize_phone(value):
    if value.startswith("8") and len(value) == 11:
        return "+7" + value[1:]
    return value


def phone_lookup_variants(value):
    """Варианты номера для проверки уникальности (8... и +7...)."""
    normalized = normalize_phone(value)
    variants = {normalized}
    if normalized.startswith("+7") and len(normalized) == 12:
        variants.add("8" + normalized[2:])
    return variants


def validate_github_url(value):
    if not value:
        return
    validator = URLValidator()
    validator(value)
    if not any(host in value.lower() for host in GITHUB_HOSTS):
        raise ValidationError("Ссылка должна вести на GitHub.")
