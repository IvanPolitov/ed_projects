# Проект 1. Async Job Runner

## Цель

Создать сервис фонового выполнения пользовательских задач. Главная цель проекта
— разобраться в `asyncio`, конкурентности, HTTP и жизненном цикле фоновой
задачи.

## REST API

- `POST /jobs` — создать задачу.
- `GET /jobs/{id}` — получить состояние и результат.
- `GET /jobs` — список задач с пагинацией и фильтрацией.
- `POST /jobs/{id}/cancel` — отменить задачу.

## Статусы задач

`PENDING -> RUNNING -> COMPLETED / FAILED / CANCELLED`

## Типы задач

1. `sleep` — ожидание N секунд.
2. `http_request` — HTTP-запрос.
3. `url_check` — проверка доступности URL и времени ответа.
4. `batch_http` — конкурентная обработка списка URL.

## Что реализовать

- `asyncio.Queue`;
- несколько worker'ов;
- ограничение concurrency;
- timeout;
- cancellation;
- retry по контракту декоратора из Pre-flight;
- graceful shutdown;
- сохранение состояния задач в PostgreSQL;
- сравнение sync / threads / processes / asyncio на отдельном benchmark;
- небольшое отдельное упражнение TCP client/server;
- генератор/итератор для последовательной выдачи задач;
- unit и integration tests.

## Контракт API и асинхронный retry

- В `POST /jobs` опиши `params` отдельной Pydantic-моделью для каждого типа
  задачи. В `GET /jobs` вынеси общие параметры пагинации в зависимость
  FastAPI. Ограничь `limit` и задай стабильный порядок выдачи.
- Для воркера сделай асинхронный вариант `retry` с тем же контрактом, что в
  Pre-flight. На каждой попытке заново вызывай и ожидай асинхронную
  функцию. Для паузы используй `asyncio.sleep` и пропускай отмену наружу.
- В API-тестах проверь `422` для неверных параметров задачи и пагинации,
  `404` для неизвестного ID и две последовательные страницы без
  повторов на неизменном наборе данных. В тесте воркера отмени задачу во
  время паузы и проверь, что следующая попытка не запускается.

## Целевая структура проекта

```text
01-async-job-runner/
├── app/
│   ├── main.py             # FastAPI и жизненный цикл воркеров
│   ├── config.py           # БД, таймауты, число воркеров
│   ├── api/
│   │   └── jobs.py         # Маршруты /jobs через APIRouter
│   ├── schemas.py          # Pydantic-модели запросов и ответов
│   ├── enums.py            # JobType и JobStatus
│   ├── service.py          # Операции над задачами и переходы статусов
│   ├── runner/
│   │   ├── manager.py      # Управление очередью и воркерами
│   │   ├── worker.py       # Чтение очереди и выполнение задач
│   │   └── handlers.py     # Обработчики четырёх типов задач
│   └── db/
│       ├── session.py      # Асинхронные сессии SQLAlchemy
│       ├── models.py       # Модели таблиц
│       └── repository.py   # Запросы к БД
├── helper/                 # Декораторы и итератор из Pre-flight
├── tests/
│   ├── conftest.py
│   ├── unit/
│   └── integration/
├── migrations/
├── alembic.ini
├── benchmarks/             # Сравнение sync, threads, processes и asyncio
├── exercises/              # Отдельное упражнение TCP client/server
└── README.md
```

## Стек

FastAPI · asyncio · aiohttp или httpx · PostgreSQL · SQLAlchemy 2.x async ·
asyncpg · Alembic · Pydantic · pytest · Docker Compose · Ruff · mypy

## Ограничения

На этом этапе не использовать Celery, RabbitMQ и Redis.
