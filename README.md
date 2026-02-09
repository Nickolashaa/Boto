# Boto — URL Shortener

Сокращатель ссылок на FastAPI + SQLite.

## Запуск

```bash
uv sync
uv run python main.py
```

Сервер запустится на `http://127.0.0.1:8000`.

## API

### POST /shortgen

Создаёт короткую ссылку.

**Запрос:**

```json
{ "url": "https://example.com/very/long/url" }
```

**Ответ:**

```json
{ "short_url": "http://127.0.0.1:8000/aBcDeF", "code": "aBcDeF" }
```

### GET /{code}

Перенаправляет (307) на оригинальный URL. Каждый переход увеличивает счётчик кликов.

```bash
curl -L http://127.0.0.1:8000/aBcDeF
```

### GET /{code}/stats

Статистика по короткой ссылке.

**Ответ:**

```json
{
  "code": "aBcDeF",
  "url": "https://example.com/very/long/url",
  "clicks": 42,
  "created_at": "2026-02-09T12:00:00"
}
```

## Структура проекта

```
app/
├── main.py           # Создание приложения, lifespan
├── endpoints.py      # Роуты
├── services.py       # LinkService — бизнес-логика
├── dependencies.py   # DI фабрики
├── schemas.py        # Pydantic модели
└── database.py       # SQLite подключение
```

## Тесты

```bash
uv run pytest tests/ -v
```

## Стек

- Python 3.13
- FastAPI
- SQLite
- pytest
