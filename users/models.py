from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from team_finder.constants import (
    USER_ABOUT_MAX_LENGTH,
    USER_NAME_MAX_LENGTH,
    USER_PHONE_MAX_LENGTH,
    USER_SURNAME_MAX_LENGTH,
)
from users.managers import UserManager


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(_("Email"), unique=True)
    name = models.CharField(_("Имя"), max_length=USER_NAME_MAX_LENGTH)
    surname = models.CharField(_("Фамилия"), max_length=USER_SURNAME_MAX_LENGTH)
    avatar = models.ImageField(_("Аватар"), upload_to="avatars/")
    phone = models.CharField(_("Телефон"), max_length=USER_PHONE_MAX_LENGTH)
    github_url = models.URLField(_("GitHub"), blank=True)
    about = models.CharField(
        _("О себе"),
        max_length=USER_ABOUT_MAX_LENGTH,
        blank=True,
    )
    registered_at = models.DateTimeField(
        _("Дата регистрации"),
        default=timezone.now,
        editable=False,
    )
    is_active = models.BooleanField(_("Активен"), default=True)
    is_staff = models.BooleanField(_("Администратор"), default=False)
    favorites = models.ManyToManyField(
        "projects.Project",
        verbose_name=_("Избранные проекты"),
        related_name="interested_users",
        blank=True,
    )

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name", "surname", "phone"]

    class Meta:
        verbose_name = _("пользователь")
        verbose_name_plural = _("пользователи")
        ordering = ["-registered_at"]

    def __str__(self):
        return f"{self.name} {self.surname}"
