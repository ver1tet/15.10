from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

COMPANY_NAME = "NovaSphere Tech"

NEWS_ITEMS = [
    {
        "date": "08 грудня 2026",
        "category": "Реліз",
        "title": "Запуск хмарної платформи NovaCloud 3.0",
        "summary": (
            "Ми представили третє покоління нашої платформи моніторингу з підтримкою "
            "автоматичного масштабування та зниженою затримкою обробки даних на 40%."
        ),
    },
    {
        "date": "24 листопада 2026",
        "category": "Партнерство",
        "title": "NovaSphere Tech відкрила R&D-хаб в Одесі",
        "summary": (
            "Новий інженерний офіс об'єднав команди Python/Django, DevOps та "
            "прикладної аналітики даних для роботи над європейськими проєктами."
        ),
    },
    {
        "date": "11 жовтня 2026",
        "category": "Освіта",
        "title": "Стартувала осіння інтернатура для Python-розробників",
        "summary": (
            "Понад 35 студентів пройшли відбір та долучилися до менторської програми "
            "під керівництвом наших архітекторів."
        ),
    },
]

MANAGEMENT_TEAM = [
    {
        "initials": "ОК",
        "name": "Олександр Коваленко",
        "role": "Генеральний директор (CEO)",
        "bio": "14 років в ІТ-індустрії. Відповідає за стратегію розвитку компанії та міжнародні партнерства.",
    },
    {
        "initials": "ІМ",
        "name": "Ірина Мельник",
        "role": "Технічна директорка (CTO)",
        "bio": "Архітекторка високонавантажених вебсистем на Python, Django та Kubernetes.",
    },
    {
        "initials": "ДС",
        "name": "Дмитро Савченко",
        "role": "Операційний директор (COO)",
        "bio": "Керує операційними процесами, доставкою проєктів і розвитком інженерних команд.",
    },
    {
        "initials": "АБ",
        "name": "Анна Бондар",
        "role": "Директорка з розвитку продуктів (CPO)",
        "bio": "Формує продуктову стратегію та відповідає за користувацький досвід усіх рішень NovaSphere.",
    },
]

OFFICES = [
    {
        "city": "Одеса (Головний офіс)",
        "address": "вул. Садова, 14, БЦ «Морський», поверх 5",
        "phone": "+38 (048) 700-12-34",
        "email": "odesa@novasphere.ua",
        "hours": "Пн–Пт: 09:00 – 18:00",
    },
    {
        "city": "Київ",
        "address": "вул. Ярославів Вал, 22, офіс 304",
        "phone": "+38 (044) 500-56-78",
        "email": "kyiv@novasphere.ua",
        "hours": "Пн–Пт: 09:00 – 18:00",
    },
]


def home(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "home.html",
        {
            "company_name": COMPANY_NAME,
            "active_page": "home",
            "latest_news": NEWS_ITEMS[:2],
        },
    )


def news(request: HttpRequest, _=None) -> HttpResponse:
    return render(
        request,
        "news.html",
        {
            "company_name": COMPANY_NAME,
            "active_page": "news",
            "news_items": NEWS_ITEMS,
        },
    )


def management(request: HttpRequest, _=None) -> HttpResponse:
    return render(
        request,
        "management.html",
        {
            "company_name": COMPANY_NAME,
            "active_page": "management",
            "team": MANAGEMENT_TEAM,
        },
    )


def about(request: HttpRequest, _=None) -> HttpResponse:
    return render(
        request,
        "about.html",
        {
            "company_name": COMPANY_NAME,
            "active_page": "about",
        },
    )


def contacts(request: HttpRequest, _=None) -> HttpResponse:
    return render(
        request,
        "contacts.html",
        {
            "company_name": COMPANY_NAME,
            "active_page": "contacts",
            "offices": OFFICES,
        },
    )
