from dataclasses import dataclass


@dataclass
class ProjectCase:
    """Користувацький клас проєктного кейсу компанії."""

    slug: str
    category: str
    category_label: str
    name: str
    client: str
    year: int
    budget_usd: int
    impact: str
    stack: list[str]
    description: str
    is_flagship: bool = False


PROJECTS: list[ProjectCase] = [
    ProjectCase(
        slug="novacloud-3",
        category="cloud",
        category_label="Cloud & DevOps",
        name="NovaCloud Monitoring 3.0",
        client="EuroLogistics Group",
        year=2026,
        budget_usd=145000,
        impact="Зниження затримки алертів на 40%, 99.98% uptime",
        stack=["Python", "Django", "Kubernetes", "Prometheus"],
        description="Хмарна система телеметрії для 450+ мікросервісів із миттєвим автоскейлінгом.",
        is_flagship=True,
    ),
    ProjectCase(
        slug="payguard-api",
        category="fintech",
        category_label="FinTech",
        name="PayGuard Anti-Fraud API",
        client="BalticBank Digital",
        year=2025,
        budget_usd=190000,
        impact="Обробка 18 000 транзакцій/хв із затримкою < 35 мс",
        stack=["Django REST Framework", "PostgreSQL", "Redis", "Docker"],
        description="Високонавантажений шлюз оцінки ризиків платежів із розумним throttling та аудитом.",
        is_flagship=True,
    ),
    ProjectCase(
        slug="logmind-ai",
        category="ai",
        category_label="AI & Analytics",
        name="LogMind Anomaly Detector",
        client="SkyTel Telecom",
        year=2026,
        budget_usd=110000,
        impact="Скорочення часу пошуку інцидентів у 3.5 раза",
        stack=["Python", "FastAPI", "PostgreSQL", "Scikit-learn"],
        description="Інтелектуальний аналізатор серверних логів, що прогнозує збої до їхньої появи.",
        is_flagship=False,
    ),
    ProjectCase(
        slug="eduportal-ua",
        category="cloud",
        category_label="Cloud & DevOps",
        name="EduStream Platform",
        client="Ukrainian STEM Network",
        year=2025,
        budget_usd=85000,
        impact="Понад 85 000 активних студентів щомісяця",
        stack=["Django", "Celery", "PostgreSQL", "Bootstrap 5"],
        description="Освітній портал для онлайн-курсів, тестів та інтерактивних лабораторних робіт.",
        is_flagship=False,
    ),
]
