# TeamFinder

Платформа для поиска команды под pet-проекты (дипломный проект Яндекс Практикума).

**Автор:** Кипа Кирилл 
почта:kipoff18@yandex.ru
git:Kipoff18

**Вариант задания:** 1 — избранные проекты и фильтрация пользователей.

## Технологический стек

- Python 3.10+
- Django 5.2
- PostgreSQL 16 (Docker Compose)
- Pillow (аватары)
- HTML/CSS/JS (готовые шаблоны в `templates_var1/`)

## Клонирование и окружение

```bash
git clone <url-репозитория>
cd team-finder-ad
python -m venv venv
```

**Windows (PowerShell):**

```powershell
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Linux / macOS:**

```bash
source venv/bin/activate
pip install -r requirements.txt
```

Скопируйте переменные окружения:

```bash
cp .env_example .env
```

Отредактируйте `.env`: задайте `DJANGO_SECRET_KEY` (можно сгенерировать через `django.core.management.utils.get_random_secret_key`).

| Переменная | Назначение |
|------------|------------|
| `DJANGO_SECRET_KEY` | Секретный ключ Django |
| `DJANGO_DEBUG` | `True` — разработка, `False` — продакшн |
| `USE_SQLITE` | `False` для PostgreSQL (сдача на ревью), `True` — локально без Docker |
| `POSTGRES_*` | Параметры подключения к БД |

## Развёртывание базы данных

```bash
docker compose up -d
```

Данные сохраняются в volume `postgres_data`.

## Миграции и демо-данные

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo
```

`seed_demo` создаёт пользователей `maria@yandex.ru`, `ivan@yandex.ru`, `anna@yandex.ru` (пароль: `password`) и по одному проекту на каждого.

## Запуск

```bash
python manage.py runserver
```

- Сайт: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- Админка: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Тесты

```bash
python manage.py test
```