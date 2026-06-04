from django.utils.translation import gettext_lazy as _

# --- Пользователь (размеры из ТЗ) ---
USER_NAME_MAX_LENGTH = 124
USER_SURNAME_MAX_LENGTH = 124
USER_PHONE_MAX_LENGTH = 12
USER_ABOUT_MAX_LENGTH = 256

# --- Проект ---
PROJECT_NAME_MAX_LENGTH = 200

PROJECT_STATUS_OPEN = "open"
PROJECT_STATUS_CLOSED = "closed"
PROJECT_STATUS_CHOICES = (
    (PROJECT_STATUS_OPEN, _("Открыт")),
    (PROJECT_STATUS_CLOSED, _("Закрыт")),
)
PROJECT_STATUS_MAX_LENGTH = max(len(value) for value, _ in PROJECT_STATUS_CHOICES)

# --- Пагинация ---
PAGINATION_PAGE_SIZE = 12

# --- Аватар ---
AVATAR_IMAGE_SIZE = 128
AVATAR_COLORS = (
    (176, 196, 222),
    (188, 210, 238),
    (205, 192, 176),
    (176, 205, 176),
    (210, 180, 200),
    (180, 200, 210),
    (200, 190, 170),
    (170, 190, 200),
)

# --- Фильтры участников (вариант 1) ---
FILTER_OWNERS_OF_FAVORITE_PROJECTS = "owners-of-favorite-projects"
FILTER_OWNERS_OF_PARTICIPATING_PROJECTS = "owners-of-participating-projects"
FILTER_INTERESTED_IN_MY_PROJECTS = "interested-in-my-projects"
FILTER_PARTICIPANTS_OF_MY_PROJECTS = "participants-of-my-projects"
