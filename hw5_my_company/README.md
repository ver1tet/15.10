# Вебдодаток «Моя Компанія» (`NovaSphere Tech`) на Django

Багатороздільний вебсайт компанії на Django із чіткою структурою URL та catch-all обробкою неіснуючих підшляхів для кожного розділу.

## Реалізовані маршрути

| Розділ | Базова адреса | Приклади catch-all адрес |
|---|---|---|
| Головна | `/` | — |
| Новини | `/news/` | `/news/yellowsubmarine/`, `/news/2026/`, `/news/last-article/` |
| Керівництво компанії | `/management/` | `/management/director/`, `/management/ceo/bio/` |
| Про компанію | `/about/` | `/about/history/`, `/about/team/2020/`, `/about/our-story/1991/` |
| Контакти | `/contacts/`, `/contact/` | `/contacts/map/`, `/contacts/odesa/tairovo/`, `/contact/us/` |

## Структура проєкту

```text
hw5_my_company/
├── manage.py
├── company_site/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   ├── tests.py
│   └── wsgi.py
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── news.html
│   ├── management.html
│   ├── about.html
│   └── contacts.html
├── screenshots/
│   ├── 01_home.png
│   └── 02_news_catchall.png
├── requirements.txt
└── README.md
```

## Запуск і тести

```bash
python -m pip install -r requirements.txt
python manage.py test company_site
python manage.py runserver
```

Після запуску відкрити в браузері: http://127.0.0.1:8000/

## Скріншоти

### Головна сторінка (`/`)
![Головна сторінка NovaSphere Tech](./screenshots/01_home.png)

### Catch-all сторінка новин (`/news/yellowsubmarine/`)
![Новини за catch-all маршрутом](./screenshots/02_news_catchall.png)
