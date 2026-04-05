# Task Manager API

REST API для управления задачами и проектами. Построен на Django REST Framework.

## Возможности

-  **JWT аутентификация** - безопасный доступ к API
-  **Управление проектами** - создание, редактирование, удаление
-  **Управление задачами** - назначение исполнителей, статусов, приоритетов
-  **Фильтрация и поиск** - гибкий поиск по задачам
-  **Права доступа** - владельцы проектов и участники
-  **Docker поддержка** - запуск в контейнере

## Технологии
- Python 3.12
- Django 6.0
- Django REST Framework
- JWT аутентификация
- Docker

## Установка и запуск

### Docker (рекомендуется)
```bash
git clone https://github.com/ТВОЙ_НИК/taskmanager-api.git
cd taskmanager-api

# Собрать и запустить
docker build -t taskmanager-api .
docker run -p 8000:8000 taskmanager-api
```

## Аутентификация

### API использует JWT токены. Получить токен:

```http
POST /api/token/
Content-Type: application/json

{
    "username": "your_username",
    "password": "your_password"
}
```
```json
{
    "access": "eyJhbGciOiJIUzI1NiIs...",
    "refresh": "eyJhbGciOiJIUzI1NiIs..."
}
```
### Или при помощи python manage.py shell
```python
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User

# Найди своего пользователя
user = User.objects.get(username='admin')  # замени на свой username

# Создай токен
refresh = RefreshToken.for_user(user)

print(f"Access token: {refresh.access_token}")
print(f"Refresh token: {refresh}")
