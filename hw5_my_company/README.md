# Вебдодаток «Моя Компанія» (`NovaSphere Tech`) на Django

Багатороздільний вебсайт компанії на Django із двома окремими додатками (`company` та `portfolio`), контролерами на класах (**Class-Based Views**), власним UI/UX (`static/css/style.css` + SVG-ілюстрації), переадресаціями та кастомною сторінкою **404**.

## Реалізовані розділи та підрозділи (6 розділів, 16 підрозділів)

| Додаток | Розділ | Базова адреса | Підрозділи | Catch-all |
|---|---|---|---|---|
| `company` | Головна | `/` | `/highlights/`, `/roadmap/` | — |
| `portfolio` | Проєкти | `/projects/` | `/projects/cloud/`, `/projects/fintech/`, `/projects/ai/` | `/projects/<path:_>/` |
| `company` | Новини | `/news/` | `/news/releases/`, `/news/events/`, `/news/press/` | `/news/<path:_>/` |
| `company` | Керівництво | `/management/` | `/management/board/`, `/management/departments/` | `/management/<path:_>/` |
| `company` | Про компанію | `/about/` | `/about/history/`, `/about/mission/`, `/about/careers/` | `/about/<path:_>/` |
| `company` | Контакти | `/contacts/`, `/contact/` | `/contacts/offices/`, `/contacts/support/`, `/contacts/feedback/` | `/contacts/<path:_>/`, `/contact/<path:_>/` |

### Переадресації та сторінка 404
- `/team/` → переадресація (`302 RedirectView`) на `/management/`
- `/blog/` → переадресація (`302 RedirectView`) на `/news/`
- Будь-який неіснуючий розділ (наприклад, `/nonexistent-section/`) → кастомна сторінка **404** (`templates/404.html`, HTTP `404 Not Found`) із кнопками навігації.

## Статичні файли (UI / UX)
- `static/css/style.css` — власна палітра, градієнтний navbar, картки з hover-ефектами, tech-pills, футер із швидкими посиланнями.
- `static/images/` — логотип `logo.svg`, ілюстрація `hero-illustration.svg`, банери офісів `office-odesa.svg` / `office-kyiv.svg`, ілюстрація `404-illustration.svg`.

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
