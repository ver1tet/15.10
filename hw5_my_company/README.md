# Вебдодаток «Моя Компанія» (`NovaSphere Tech`) на Django

Багатороздільний вебсайт компанії на Django з окремим додатком `company`, контролерами на класах (**Class-Based Views**, `TemplateView`), підрозділами для кожного з 5 розділів та catch-all обробкою неіснуючих підшляхів.

## Реалізовані розділи та підрозділи

| Розділ | Базова адреса | Підрозділи | Catch-all |
|---|---|---|---|
| Головна | `/` | `/highlights/`, `/roadmap/` | — |
| Новини | `/news/` | `/news/releases/`, `/news/events/`, `/news/press/` | `/news/<path:_>/` |
| Керівництво | `/management/` | `/management/board/`, `/management/departments/` | `/management/<path:_>/` |
| Про компанію | `/about/` | `/about/history/`, `/about/mission/`, `/about/careers/` | `/about/<path:_>/` |
| Контакти | `/contacts/`, `/contact/` | `/contacts/offices/`, `/contacts/support/`, `/contacts/feedback/` | `/contacts/<path:_>/`, `/contact/<path:_>/` |

## Архітектура

- **`company/`** — окремий Django-додаток:
  - `views.py` — базовий CBV `BaseCompanyView(TemplateView)` та 18 контролерів на класах для розділів і підрозділів;
  - `urls.py` — маршрути розділів, підрозділів і catch-all;
  - `data.py` — структуровані дані компанії;
  - `tests.py` — автотести всіх маршрутів (основних, підрозділів і catch-all).
- **`company_site/`** — конфігурація проєкту (`settings.py`, `urls.py` з `include("company.urls")`).
- **`templates/`** — `base.html` (випадаючі меню для кожного розділу), 5 основних шаблонів і 10 шаблонів підрозділів у `templates/company/`.

## Запуск і тести

```bash
python -m pip install -r requirements.txt
python manage.py test company
python manage.py runserver
```

Після запуску відкрити в браузері: http://127.0.0.1:8000/

## Скріншоти

### Головна сторінка (`/`)
![Головна сторінка NovaSphere Tech](./screenshots/01_home.png)

### Catch-all сторінка новин (`/news/yellowsubmarine/`)
![Новини за catch-all маршрутом](./screenshots/02_news_catchall.png)

### Підрозділ «Керівники відділів» (`/management/departments/`)
![Підрозділ Керівники відділів](./screenshots/03_subsection_departments.png)
