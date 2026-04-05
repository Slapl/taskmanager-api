# Task Manager API

REST API для управления задачами и проектами. Построен на Django REST Framework.

## Возможности

-  **JWT аутентификация** - безопасный доступ к API
-  **Управление проектами** - создание, редактирование, удаление
-  **Управление задачами** - назначение исполнителей, статусы, приоритеты
-  **Фильтрация и поиск** - гибкий поиск по задачам
-  **Права доступа** - владельцы проектов и участники
-  **Docker поддержка** - запуск в контейнере

## 🛠 Технологии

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