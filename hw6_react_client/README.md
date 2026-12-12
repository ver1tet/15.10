# Окремий React-клієнт для Django-проєкту «Моя Компанія» (`NovaSphere Tech`)

Локальний клієнтський застосунок на **React 19 + Vite** (`http://127.0.0.1:5173/`), який взаємодіє з локальним Django-сервером [`hw5_my_company`](../hw5_my_company/) (`http://127.0.0.1:8000/api/`) через `fetch()` і CORS.

## Взаємодія React ⇄ Django

- `GET http://127.0.0.1:8000/api/overview/` — завантаження зведеної статистики та всіх 5 таблиць SQLite (`departments`, `employees`, `news`, `offices`, `vacancies`).
- `POST http://127.0.0.1:8000/api/vacancies/` — створення нової вакансії з форми в React (повертає `HTTP 201 Created`).
- `DELETE http://127.0.0.1:8000/api/vacancies/<id>/` — видалення вакансії за ID.
- На стороні Django додано `LocalCorsMiddleware` ([`company/middleware.py`](../hw5_my_company/company/middleware.py)) та JSON-ендпоінти ([`company/api_views.py`](../hw5_my_company/company/api_views.py)).

## Запуск

1. Запустити Django-сервер (термінал 1):
```bash
cd ../hw5_my_company
python manage.py runserver 127.0.0.1:8000
```

2. Запустити React-клієнт (термінал 2):
```bash
cd ../hw6_react_client
npm install
npm run dev
```

3. Відкрити в браузері: http://127.0.0.1:5173/

## Скріншот роботи React-клієнта з Django API

![React клієнт і живі запити на Django API](./screenshots/01_react_django_api.png)
