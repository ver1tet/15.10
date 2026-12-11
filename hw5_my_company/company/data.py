from dataclasses import dataclass


@dataclass
class NewsArticle:
    """Користувацький клас новини компанії."""

    date: str
    category: str
    section: str
    title: str
    summary: str
    read_minutes: int
    is_featured: bool = False


@dataclass
class Employee:
    """Користувацький клас співробітника / керівника компанії."""

    initials: str
    name: str
    role: str
    group: str
    experience_years: int
    bio: str
    projects_led: int = 0

    def seniority_badge(self) -> str:
        if self.experience_years >= 12:
            return "Executive Veteran"
        if self.experience_years >= 8:
            return "Senior Leader"
        return "Lead Specialist"


COMPANY_NAME = "NovaSphere Tech"

COMPANY_PROFILE = {
    "name": COMPANY_NAME,
    "founded": 2018,
    "hq": {
        "city": "Одеса",
        "country": "Україна",
        "timezone": "EET (UTC+2)",
    },
    "stats": {
        "years": 8,
        "projects": 120,
        "engineers": 65,
        "sla": 99.9,
    },
    "announcement": {
        "active": True,
        "badge": "NovaCloud 3.0",
        "text": "Відкрито набір на зимову Python/Django інтернатуру 2026 в Одесі та онлайн!",
    },
    "tech_stack": [
        "Python 3.12",
        "Django & DRF",
        "PostgreSQL",
        "Docker & Kubernetes",
        "Redis & Celery",
        "CI/CD & Pytest",
    ],
}

HIGHLIGHTS = [
    {
        "year": "2026",
        "title": "Топ-10 українських продуктових Python-команд",
        "detail": "Відзнака за надійність хмарних рішень та відкриту інженерну культуру.",
    },
    {
        "year": "2025",
        "title": "Сертифікація ISO/IEC 27001",
        "detail": "Підтвердження міжнародних стандартів інформаційної безпеки для корпоративних клієнтів.",
    },
    {
        "year": "2024",
        "title": "1 000 000+ активних користувачів",
        "detail": "Платформи, створені нашою командою, щоденно обслуговують понад мільйон запитів.",
    },
]

ROADMAP = [
    {
        "quarter": "Q1 2026",
        "goal": "Запуск NovaCloud 3.0",
        "status": "Виконано",
        "description": "Повна міграція клієнтів на нову систему автоскейлінгу.",
    },
    {
        "quarter": "Q2 2026",
        "goal": "AI-асистент аналітики логів",
        "status": "У роботі",
        "description": "Автоматичне виявлення аномалій у мікросервісах у реальному часі.",
    },
    {
        "quarter": "Q4 2026",
        "goal": "Європейський дата-центр у Варшаві",
        "status": "Заплановано",
        "description": "Зменшення затримки для клієнтів із Центральної Європи.",
    },
]

NEWS_ITEMS: list[NewsArticle] = [
    NewsArticle(
        date="08 грудня 2026",
        category="Реліз",
        section="releases",
        title="Запуск хмарної платформи NovaCloud 3.0",
        summary=(
            "Ми представили третє покоління нашої платформи моніторингу з підтримкою "
            "автоматичного масштабування та зниженою затримкою обробки даних на 40%."
        ),
        read_minutes=4,
        is_featured=True,
    ),
    NewsArticle(
        date="24 листопада 2026",
        category="Подія",
        section="events",
        title="NovaSphere Tech відкрила R&D-хаб в Одесі",
        summary=(
            "Новий інженерний офіс об'єднав команди Python/Django, DevOps та "
            "прикладної аналітики даних для роботи над європейськими проєктами."
        ),
        read_minutes=3,
        is_featured=True,
    ),
    NewsArticle(
        date="11 жовтня 2026",
        category="Подія",
        section="events",
        title="Стартувала осіння інтернатура для Python-розробників",
        summary=(
            "Понад 35 студентів пройшли відбір та долучилися до менторської програми "
            "під керівництвом наших архітекторів."
        ),
        read_minutes=2,
        is_featured=False,
    ),
    NewsArticle(
        date="02 жовтня 2026",
        category="Прес-реліз",
        section="press",
        title="Офіційне партнерство з європейським фінтех-консорціумом",
        summary=(
            "NovaSphere Tech стала технологічним партнером із побудови захищених "
            "платіжних шлюзів на базі Django REST Framework."
        ),
        read_minutes=5,
        is_featured=False,
    ),
]

MANAGEMENT_TEAM: list[Employee] = [
    Employee(
        initials="ОК",
        name="Олександр Коваленко",
        role="Генеральний директор (CEO)",
        group="board",
        experience_years=14,
        bio="Відповідає за стратегію розвитку компанії та міжнародні партнерства.",
        projects_led=42,
    ),
    Employee(
        initials="ІМ",
        name="Ірина Мельник",
        role="Технічна директорка (CTO)",
        group="board",
        experience_years=12,
        bio="Архітекторка високонавантажених вебсистем на Python, Django та Kubernetes.",
        projects_led=38,
    ),
    Employee(
        initials="ДС",
        name="Дмитро Савченко",
        role="Операційний директор (COO)",
        group="board",
        experience_years=10,
        bio="Керує операційними процесами, доставкою проєктів і розвитком інженерних команд.",
        projects_led=29,
    ),
    Employee(
        initials="АБ",
        name="Анна Бондар",
        role="Директорка з розвитку продуктів (CPO)",
        group="board",
        experience_years=9,
        bio="Формує продуктову стратегію та відповідає за користувацький досвід усіх рішень NovaSphere.",
        projects_led=24,
    ),
]

DEPARTMENT_HEADS = [
    {
        "initials": "МТ",
        "name": "Максим Ткаченко",
        "department": "Backend & Python Engineering",
        "team_size": 24,
        "experience_years": 9,
        "focus": "Django, DRF, FastAPI, мікросервіси та бази даних PostgreSQL.",
    },
    {
        "initials": "ОС",
        "name": "Олена Сидоренко",
        "department": "QA & Automation",
        "team_size": 12,
        "experience_years": 7,
        "focus": "Автоматизоване тестування API, CI/CD-пайплайни та навантажувальні тести.",
    },
    {
        "initials": "ВЛ",
        "name": "Віталій Лисенко",
        "department": "Cloud & DevOps",
        "team_size": 10,
        "experience_years": 8,
        "focus": "Docker, Kubernetes, Terraform та моніторинг 24/7.",
    },
]

COMPANY_HISTORY = [
    ("2018", "Заснування компанії в Одесі командою з 5 Python-інженерів."),
    ("2020", "Вихід на ринок ЄС та запуск першого корпоративного SaaS-продукту."),
    ("2023", "Відкриття офісу в Києві, команда зросла до 50 спеціалістів."),
    ("2026", "Реліз NovaCloud 3.0 та відкриття нового R&D-хабу в Одесі."),
]

VACANCIES = [
    {
        "title": "Middle Python / Django Developer",
        "location": "Одеса / Remote",
        "stack": "Python 3.12, Django, DRF, PostgreSQL, Docker",
    },
    {
        "title": "Junior QA Automation Engineer",
        "location": "Київ / Remote",
        "stack": "Python, Pytest, Playwright, GitHub Actions",
    },
    {
        "title": "DevOps Engineer",
        "location": "Remote",
        "stack": "Linux, Kubernetes, Terraform, Prometheus",
    },
]

OFFICES = [
    {
        "city": "Одеса (Головний офіс)",
        "address": "вул. Садова, 14, БЦ «Морський», поверх 5",
        "phone": "+38 (048) 700-12-34",
        "email": "odesa@novasphere.ua",
        "hours": "Пн–Пт: 09:00 – 18:00",
        "image": "images/office-odesa.svg",
    },
    {
        "city": "Київ",
        "address": "вул. Ярославів Вал, 22, офіс 304",
        "phone": "+38 (044) 500-56-78",
        "email": "kyiv@novasphere.ua",
        "hours": "Пн–Пт: 09:00 – 18:00",
        "image": "images/office-kyiv.svg",
    },
]

SUPPORT_CHANNELS = [
    {
        "channel": "Технічна підтримка 24/7",
        "contact": "support@novasphere.ua",
        "sla": "Відповідь до 15 хвилин для корпоративних клієнтів",
    },
    {
        "channel": "Відділ продажів і партнерств",
        "contact": "sales@novasphere.ua",
        "sla": "Відповідь протягом 1 робочого дня",
    },
    {
        "channel": "HR та стажування",
        "contact": "careers@novasphere.ua",
        "sla": "Розгляд резюме до 3 робочих днів",
    },
]
