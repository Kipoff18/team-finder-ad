from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from team_finder.constants import (
    PROJECT_NAME_MAX_LENGTH,
    PROJECT_STATUS_CHOICES,
    PROJECT_STATUS_MAX_LENGTH,
    PROJECT_STATUS_OPEN,
)


class Project(models.Model):
    name = models.CharField(_("Название"), max_length=PROJECT_NAME_MAX_LENGTH)
    description = models.TextField(_("Описание"), blank=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name=_("Автор"),
        on_delete=models.CASCADE,
        related_name="owned_projects",
    )
    created_at = models.DateTimeField(_("Дата публикации"), auto_now_add=True)
    github_url = models.URLField(_("GitHub"), blank=True)
    status = models.CharField(
        _("Статус"),
        max_length=PROJECT_STATUS_MAX_LENGTH,
        choices=PROJECT_STATUS_CHOICES,
        default=PROJECT_STATUS_OPEN,
    )
    participants = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        verbose_name=_("Участники"),
        related_name="participated_projects",
        blank=True,
    )

    class Meta:
        verbose_name = _("проект")
        verbose_name_plural = _("проекты")
        ordering = ["-created_at"]

    def __str__(self):
        return self.name
