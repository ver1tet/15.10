# Вебдодаток «Моя Компанія» (`NovaSphere Tech`) на Django

Багатороздільний вебсайт компанії на Django із двома окремими додатками (`company` та `portfolio`), контролерами на класах (**Class-Based Views**), складними контекстними словниками з користувацькими класами, кастомними фільтрами шаблонів, наслідуванням блоків через `{{ block.super }}`, власним UI/UX, переадресаціями та кастомною сторінкою **404**.

## Реалізовані розділи та підрозділи (6 розділів, 16 підрозділів)

| Додаток | Розділ | Базова адреса | Підрозділи | Catch-all |
|---|---|---|---|---|
| `company` | Головна | `/` | `/highlights/`, `/roadmap/` | — |
| `portfolio` | Проєкти | `/projects/` | `/projects/cloud/`, `/projects/fintech/`, `/projects/ai/` | `/projects/<path:_>/` |
| `company` | Новини | `/news/` | `/news/releases/`, `/news/events/`, `/news/press/` | `/news/<path:_>/` |
| `company` | Керівництво | `/management/` | `/management/board/`, `/management/departments/` | `/management/<path:_>/` |
| `company` | Про компанію | `/about/` | `/about/history/`, `/about/mission/`, `/about/careers/` | `/about/<path:_>/` |
| `company` | Контакти | `/contacts/`, `/contact/` | `/contacts/offices/`, `/contacts/support/`, `/contacts/feedback/` | `/contacts/<path:_>/`, `/contact/<path:_>/` |

## Шаблони, дані та фільтри

- **Користувацькі класи та складні словники:**
  - `Employee` і `NewsArticle` (`company/data.py`), `ProjectCase` (`portfolio/data.py`);
  - передаються у шаблони всередині вкладених словників `company_profile`, `home_bundle`, `news_bundle`, `team_directory`, `portfolio_bundle`.
- **Конструкції шаблонів:** `{% with %}`, `{% if / else / endif %}`, `{% for %}` (`forloop.counter`).
- **Стандартні фільтри:** `length`, `upper`, `truncatewords`, `join`, `default`.
- **Кастомні фільтри** (`company/templatetags/company_filters.py`):
  - `format_experience` — правильне відмінювання років досвіду (`14 років досвіду`, `1 рік досвіду`, `3 роки досвіду`);
  - `format_budget` — форматування бюджету (`$145 000`);
  - `reading_time` — орієнтовний час читання (`~4 хв читання`).
- **Наслідування даних із `base.html`:** блоки `{% block title %}`, `{% block announcement_bar %}` та `{% block page_intro %}` у `base.html` розширюються дочірніми розділами (`home.html`, `news.html`, `management.html`, `about.html`, `portfolio/projects.html`) за допомогою `{{ block.super }}`.

### Переадресації та сторінка 404
- `/team/` → переадресація (`302 RedirectView`) на `/management/`
- `/blog/` → переадресація (`302 RedirectView`) на `/news/`
- Будь-який неіснуючий розділ (наприклад, `/nonexistent-section/`) → кастомна сторінка **404** (`templates/404.html`, HTTP `404 Not Found`).

## Моделі БД та міграції (`company/models.py` + `db.sqlite3`)

У файлі [`company/models.py`](./company/models.py) створено 5 Django-моделей (по 5 полів у кожній), згенеровано міграцію [`company/migrations/0001_initial.py`](./company/migrations/0001_initial.py) та застосовано її до [`db.sqlite3`](./db.sqlite3) (порожні таблиці):

1. `Department` (`company_department`) — `name`, `slug`, `head_name`, `team_size`, `focus`
2. `Employee` (`company_employee`) — `full_name`, `role`, `department` (`ForeignKey`), `experience_years`, `bio`
3. `NewsArticle` (`company_newsarticle`) — `title`, `category`, `summary`, `published_at`, `is_featured`
4. `Office` (`company_office`) — `city`, `address`, `phone`, `email`, `working_hours`
5. `Vacancy` (`company_vacancy`) — `title`, `location`, `tech_stack`, `salary_usd`, `is_open`

## Запуск і тести

```bash
python -m pip install -r requirements.txt
python manage.py test company portfolio
python manage.py runserver
```

Після запуску відкрити в браузері: http://127.0.0.1:8000/

## Скріншоти

### Оновлена головна сторінка з UI/UX
![Оновлена головна сторінка](./screenshots/04_ui_ux_home.png)

### Новий додаток `portfolio` — Проєкти та кейси (`/projects/`)
![Проєкти та кейси](./screenshots/05_portfolio_projects.png)

### Кастомна сторінка 404 (`/nonexistent-section/`)
![Кастомна сторінка 404](./screenshots/06_custom_404.png)

### Кастомна адмін-панель (`/admin-panel/`) — Відділи та Співробітники
![Кастомна адмінка — Відділи та Співробітники](./screenshots/07_custom_admin_top.png)

### Кастомна адмін-панель (`/admin-panel/`) — Новини, Офіси та Вакансії
![Кастомна адмінка — Новини, Офіси та Вакансії](./screenshots/08_custom_admin_tables.png)

### Авторизація та реєстрація (в пам'яті) — Захищена головна сторінка (`/`)
- `/register/` — реєстрація (логін, email, пароль + підтвердження) із миттєвим входом;
- `/login/` — авторизація (демо-акаунт: `demo` / `demo1234`), `/logout/` — вихід;
- неавторизований доступ до `/` автоматично перенаправляється на `/login/`;
- у шапці сайту відображається **«Добрий день, [логін]!»**, на головній є кнопка **«Вийти з облікового запису»**.

![Захищена головна сторінка після реєстрації](./screenshots/09_auth_home_logged_in.png)

### Посторінкове виведення каталогу послуг (`/services/`, 112 записів: 25-25-25-25-12)
- Модель `Service` (`company_service`, міграція `0002_service.py`) заповнена `112` послугами;
- `ServiceListView(ListView)` із `paginate_by = 25` розбиває каталог рівно на 5 сторінок (`25-25-25-25-12`).

#### Сторінка 1 (`1–25 із 112`)
![Пагінація — сторінка 1](./screenshots/10_pagination_page1.png)

#### Сторінка 5 (`101–112 із 112`, 12 елементів)
![Пагінація — сторінка 5](./screenshots/11_pagination_page5.png)

### Django REST Framework API (`/api/v1/`)

Реалізовано версіоноване RESTful API на базі **Django REST Framework** (`ModelViewSet`, `ModelSerializer`, `DefaultRouter`, `PageNumberPagination` по 25 елементів):

| Ендпоінт | Методи | Опис |
|---|---|---|
| `/api/v1/` | `GET` | DRF Browsable API Root зі списком усіх колекцій |
| `/api/v1/overview/` | `GET` | Зведена інформація про компанію та лічильники всіх таблиць |
| `/api/v1/departments/` | `GET, POST` | Колекція відділів (та `/api/v1/departments/<id>/`) |
| `/api/v1/employees/` | `GET, POST` | Колекція співробітників (фільтр `?department=<slug>`) |
| `/api/v1/news/` | `GET, POST` | Колекція новин (фільтр `?category=releases\|events\|press`) |
| `/api/v1/offices/` | `GET, POST` | Колекція офісів компанії |
| `/api/v1/vacancies/` | `GET, POST` | Колекція вакансій (фільтр `?is_open=true\|false`) |
| `/api/v1/services/` | `GET, POST` | Посторінкова колекція послуг (`112` записів, `PAGE_SIZE = 25`) |

#### DRF Browsable API Root (`/api/v1/`)
![DRF API Root](./screenshots/12_drf_api_root.png)

#### DRF Browsable API — Колекція послуг із пагінацією (`/api/v1/services/`)
![DRF Service List Browsable API](./screenshots/13_drf_services_browsable.png)

#### Чиста JSON-відповідь сервера (`/api/v1/employees/?format=json`)
![DRF Employees JSON Response](./screenshots/14_drf_employees_json.png)

### Вбудована Django Admin (`/admin/`) та фото послуг (`Service.photo`)

- У [`company/admin.py`](./company/admin.py) зареєстровано всі 6 моделей (`Department`, `Employee`, `NewsArticle`, `Office`, `Vacancy`, `Service`).
- До моделі `Service` додано поле `photo = models.ImageField(upload_to="services/")` (міграція `0003_service_photo.py`), налаштовано `MEDIA_URL = "/media/"` та `MEDIA_ROOT`.
- В адмінці `ServiceAdmin` показує мініатюру прикріпленого фото (`photo_preview`), а на сторінці `/services/` та в DRF API `/api/v1/services/` фото автоматично відображаються для кожної послуги.
- Суперкористувач Django Admin: `admin` / `admin123`.

#### Django Admin — список послуг із прев'ю фото (`/admin/company/service/`)
![Django Admin Service Photo Preview](./screenshots/15_django_admin_services_photo.png)

#### Каталог послуг із прикріпленими фото (`/services/`)
![Каталог послуг із фото](./screenshots/16_services_with_photos.png)
