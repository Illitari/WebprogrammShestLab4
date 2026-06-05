# Auto Parts API (Lab 4)

REST API для управления автозапчастями с автоматизированной документацией OpenAPI/Swagger.

Проект продолжает лабораторную работу №3 и сохраняет:
- JWT аутентификацию через HttpOnly cookies;
- OAuth 2.0 вход через Yandex ID;
- CRUD для запчастей;
- Soft Delete;
- Docker Compose запуск.

## Что добавлено в лабораторной №4

- Автоматическая OpenAPI-спецификация на основе FastAPI/Pydantic.
- Swagger UI по адресу `/docs` только в development/local режиме.
- Отключение `/docs` и `/openapi.json` в production.
- Security schemes для `access_token`, `refresh_token`, Bearer JWT и Yandex OAuth.
- Примеры тел запросов, успешных ответов и основных ошибок.
- Описания DTO, полей, статусов и тегов эндпоинтов.

## Быстрый старт

Скопируйте `.env.example` в `.env` и при необходимости задайте OAuth-ключи:

```bash
cp .env.example .env
```

Запуск:

```bash
docker compose -f docker-compose.lab4.yml up -d --build
```

API будет доступно на:

```text
http://localhost:4204
```

Swagger UI в development:

```text
http://localhost:4204/docs
```

OpenAPI JSON в development:

```text
http://localhost:4204/openapi.json
```

## Переменные окружения

Пример `.env`:

```env
DB_USER=postgres
DB_PASSWORD=postgres
DB_NAME=auto_parts_db_lab4
DB_HOST=postgres
DB_PORT=5432

APP_PORT=4204
APP_ENV=development
SWAGGER_ENABLED=true

JWT_ACCESS_SECRET=super_secret_access_key_change_in_prod
JWT_REFRESH_SECRET=super_secret_refresh_key_change_in_prod
JWT_ACCESS_EXPIRATION=15m
JWT_REFRESH_EXPIRATION=7d

YANDEX_CLIENT_ID=your_client_id
YANDEX_CLIENT_SECRET=your_client_secret
YANDEX_CALLBACK_URL=http://localhost:4204/auth/oauth/yandex/callback
```

Для проверки production-режима:

```env
APP_ENV=production
SWAGGER_ENABLED=true
```

После перезапуска `/docs` и `/openapi.json` должны возвращать 404.

## Docker

Compose project:

```text
auto_parts_lab4
```

Контейнеры:

```text
auto_parts_api_lab4
auto_parts_db_lab4
```

Порты:

```text
4204:4200  # приложение
5435:5432  # PostgreSQL
```

## Основные эндпоинты

Authentication:
- `POST /auth/register`
- `POST /auth/login`
- `POST /auth/refresh`
- `GET /auth/whoami`
- `POST /auth/logout`
- `POST /auth/logout-all`
- `GET /auth/oauth/{provider}`
- `GET /auth/oauth/{provider}/callback`
- `POST /auth/forgot-password`
- `POST /auth/reset-password`

Auto Parts:
- `GET /api/v1/parts`
- `POST /api/v1/parts`
- `GET /api/v1/parts/{part_id}`
- `PUT /api/v1/parts/{part_id}`
- `PATCH /api/v1/parts/{part_id}`
- `DELETE /api/v1/parts/{part_id}`

## Проверка Swagger

1. Откройте `http://localhost:4204/docs`.
2. Выполните `POST /auth/register`.
3. Выполните `POST /auth/login`.
4. После установки cookies вызовите `GET /auth/whoami`.
5. Проверьте CRUD-методы `/api/v1/parts`.
6. Убедитесь, что защищенные методы помечены security-схемой.

## Безопасность документации

В production документация отключается на уровне FastAPI:

- `docs_url=None`;
- `redoc_url=None`;
- `openapi_url=None`, если `APP_ENV=production`.

Поэтому Swagger UI и OpenAPI JSON не публикуются в боевой среде.
