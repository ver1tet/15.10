from django.db import models


class Department(models.Model):
    """Відділ компанії."""

    name = models.CharField("Назва відділу", max_length=120, unique=True)
    slug = models.SlugField("URL-ідентифікатор", max_length=120, unique=True)
    head_name = models.CharField("Керівник відділу", max_length=120)
    team_size = models.PositiveIntegerField("Кількість спеціалістів", default=1)
    focus = models.TextField("Основний напрям роботи")

    class Meta:
        verbose_name = "Відділ"
        verbose_name_plural = "Відділи"
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class Employee(models.Model):
    """Співробітник або керівник компанії."""

    full_name = models.CharField("П.І.Б.", max_length=150)
    role = models.CharField("Посада", max_length=120)
    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="employees",
        verbose_name="Відділ",
    )
    experience_years = models.PositiveSmallIntegerField("Досвід (років)", default=0)
    bio = models.TextField("Коротка біографія")

    class Meta:
        verbose_name = "Співробітник"
        verbose_name_plural = "Співробітники"
        ordering = ["-experience_years", "full_name"]

    def __str__(self) -> str:
        return f"{self.full_name} — {self.role}"


class NewsArticle(models.Model):
    """Новина або прес-реліз компанії."""

    class Category(models.TextChoices):
        RELEASES = "releases", "Реліз"
        EVENTS = "events", "Подія"
        PRESS = "press", "Прес-реліз"

    title = models.CharField("Заголовок", max_length=200)
    category = models.CharField(
        "Категорія",
        max_length=20,
        choices=Category.choices,
        default=Category.RELEASES,
    )
    summary = models.TextField("Короткий зміст")
    published_at = models.DateField("Дата публікації")
    is_featured = models.BooleanField("Головна новина", default=False)

    class Meta:
        verbose_name = "Новина"
        verbose_name_plural = "Новини"
        ordering = ["-published_at"]

    def __str__(self) -> str:
        return self.title


class Office(models.Model):
    """Офіс або представництво компанії."""

    city = models.CharField("Місто", max_length=100)
    address = models.CharField("Адреса", max_length=255)
    phone = models.CharField("Телефон", max_length=40)
    email = models.EmailField("Контактний email")
    working_hours = models.CharField("Графік роботи", max_length=100)

    class Meta:
        verbose_name = "Офіс"
        verbose_name_plural = "Офіси"
        ordering = ["city"]

    def __str__(self) -> str:
        return f"{self.city} ({self.address})"


class Vacancy(models.Model):
    """Відкрита вакансія компанії."""

    title = models.CharField("Назва вакансії", max_length=150)
    location = models.CharField("Локація", max_length=120)
    tech_stack = models.CharField("Технологічний стек", max_length=255)
    salary_usd = models.PositiveIntegerField("Орієнтовна зарплата (USD)", null=True, blank=True)
    is_open = models.BooleanField("Вакансія відкрита", default=True)

    class Meta:
        verbose_name = "Вакансія"
        verbose_name_plural = "Вакансії"
        ordering = ["-is_open", "title"]

    def __str__(self) -> str:
        return f"{self.title} ({self.location})"


class Service(models.Model):
    """Послуга або ІТ-продукт компанії для каталогу з пагінацією."""

    title = models.CharField("Назва послуги", max_length=180)
    sku = models.CharField("Артикул", max_length=32, unique=True)
    category = models.CharField("Категорія", max_length=60)
    price_usd = models.PositiveIntegerField("Вартість (USD)")
    delivery_days = models.PositiveSmallIntegerField("Термін (днів)", default=14)
    description = models.TextField("Опис послуги")
    photo = models.ImageField("Фото послуги", upload_to="services/", null=True, blank=True)

    class Meta:
        verbose_name = "Послуга"
        verbose_name_plural = "Послуги"
        ordering = ["id"]

    def __str__(self) -> str:
        return f"[{self.sku}] {self.title}"
