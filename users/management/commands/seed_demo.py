from django.core.management.base import BaseCommand

from projects.models import Project
from users.models import User


class Command(BaseCommand):
    help = "Создаёт демо-пользователей и проекты для проверки приложения."

    def handle(self, *args, **options):
        users_data = [
            ("maria@yandex.ru", "Maria", "Ivanova", "+79161111111", "password"),
            ("ivan@yandex.ru", "Ivan", "Petrov", "+79162222222", "password"),
            ("anna@yandex.ru", "Anna", "Sidorova", "+79163333333", "password"),
        ]
        users = []
        for email, name, surname, phone, password in users_data:
            user, created = User.objects.get_or_create(
                email=email,
                defaults={
                    "name": name,
                    "surname": surname,
                    "phone": phone,
                },
            )
            if created:
                user.set_password(password)
                user.save()
                self.stdout.write(self.style.SUCCESS(f"Создан пользователь {email}"))
            else:
                self.stdout.write(f"Пользователь {email} уже существует")
            users.append(user)

        projects_data = [
            (users[0], "TeamFinder Mobile", "Мобильное приложение для поиска команды."),
            (users[1], "Open Source Hub", "Платформа для open-source инициатив."),
            (users[2], "Design System Kit", "UI-kit для pet-проектов."),
        ]
        for owner, name, description in projects_data:
            project, created = Project.objects.get_or_create(
                name=name,
                owner=owner,
                defaults={"description": description},
            )
            if created:
                project.participants.add(owner)
                self.stdout.write(self.style.SUCCESS(f"Создан проект {name}"))
            else:
                self.stdout.write(f"Проект {name} уже существует")

        self.stdout.write(self.style.SUCCESS("Готово."))
