from datetime import date
from typing import Any

from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.utils.text import slugify
from django.views.generic import ListView, TemplateView

from . import auth_store, data
from .models import Department, Employee, NewsArticle, Office, Service, Vacancy


class BaseCompanyView(TemplateView):
    """Базовий class-based контролер для всіх сторінок і підрозділів компанії."""

    active_page: str = ""
    active_subpage: str = ""

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["company_name"] = data.COMPANY_NAME
        context["company_profile"] = data.COMPANY_PROFILE
        context["active_page"] = self.active_page
        context["active_subpage"] = self.active_subpage
        context["current_user"] = self.request.session.get("auth_user")
        return context


# --- Авторизація та реєстрація (зберігання в пам'яті) ---


class LoginView(BaseCompanyView):
    template_name = "company/login.html"
    active_page = "login"

    def dispatch(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        if request.session.get("auth_user"):
            return redirect("home")
        return super().dispatch(request, *args, **kwargs)

    def post(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = auth_store.authenticate_user(username, password)
        if user is None:
            messages.error(request, "Невірний логін або пароль.")
            return self.render_to_response(self.get_context_data(entered_username=username))

        request.session["auth_user"] = user.username
        messages.success(request, f"Ласкаво просимо, {user.username}!")
        return redirect("home")


class RegisterView(BaseCompanyView):
    template_name = "company/register.html"
    active_page = "register"

    def dispatch(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        if request.session.get("auth_user"):
            return redirect("home")
        return super().dispatch(request, *args, **kwargs)

    def post(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        password_confirm = request.POST.get("password_confirm", "")

        if password != password_confirm:
            messages.error(request, "Пароль і підтвердження пароля не збігаються.")
            return self.render_to_response(
                self.get_context_data(entered_username=username, entered_email=email)
            )

        ok, msg = auth_store.register_user(username, email, password)
        if not ok:
            messages.error(request, msg)
            return self.render_to_response(
                self.get_context_data(entered_username=username, entered_email=email)
            )

        request.session["auth_user"] = username
        messages.success(request, f"Обліковий запис «{username}» створено. Ви увійшли на сайт!")
        return redirect("home")


class LogoutView(BaseCompanyView):
    def post(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        request.session.pop("auth_user", None)
        messages.success(request, "Ви успішно вийшли з облікового запису.")
        return redirect("login")

    def get(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        request.session.pop("auth_user", None)
        messages.success(request, "Ви успішно вийшли з облікового запису.")
        return redirect("login")


# --- 1. Головна та підрозділи ---


class HomeView(BaseCompanyView):
    template_name = "home.html"
    active_page = "home"
    active_subpage = "overview"

    def dispatch(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        if not request.session.get("auth_user"):
            messages.error(request, "Для доступу до головної сторінки необхідно увійти в систему.")
            return redirect("login")
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["home_bundle"] = {
            "latest_news": data.NEWS_ITEMS[:2],
            "featured_leaders": data.MANAGEMENT_TEAM[:2],
            "metrics": data.COMPANY_PROFILE["stats"],
        }
        return context


class HomeHighlightsView(BaseCompanyView):
    template_name = "company/home_highlights.html"
    active_page = "home"
    active_subpage = "highlights"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["highlights"] = data.HIGHLIGHTS
        return context


class HomeRoadmapView(BaseCompanyView):
    template_name = "company/home_roadmap.html"
    active_page = "home"
    active_subpage = "roadmap"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["roadmap"] = data.ROADMAP
        return context


# --- 2. Новини та підрозділи ---


class NewsListView(BaseCompanyView):
    template_name = "news.html"
    active_page = "news"
    active_subpage = "all"
    news_filter: str | None = None
    section_title: str = "Усі новини компанії"
    section_subtitle: str = "Останні релізи, події та оголошення NovaSphere Tech."

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        if self.news_filter:
            articles = [n for n in data.NEWS_ITEMS if n.section == self.news_filter]
        else:
            articles = data.NEWS_ITEMS
        context["news_bundle"] = {
            "meta": {
                "title": self.section_title,
                "subtitle": self.section_subtitle,
                "filter_key": self.news_filter or "all",
                "featured_count": sum(1 for a in articles if a.is_featured),
            },
            "articles": articles,
        }
        return context


class NewsReleasesView(NewsListView):
    active_subpage = "releases"
    news_filter = "releases"
    section_title = "Релізи продуктів"
    section_subtitle = "Оновлення платформи NovaCloud та технічні запуски."


class NewsEventsView(NewsListView):
    active_subpage = "events"
    news_filter = "events"
    section_title = "Події та конференції"
    section_subtitle = "Мітапи, відкриття хабів та освітні програми компанії."


class NewsPressView(NewsListView):
    active_subpage = "press"
    news_filter = "press"
    section_title = "Прес-релізи для ЗМІ"
    section_subtitle = "Офіційні заяви та новини партнерств."


# --- 3. Керівництво та підрозділи ---


class ManagementView(BaseCompanyView):
    template_name = "management.html"
    active_page = "management"
    active_subpage = "overview"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        total_exp = sum(member.experience_years for member in data.MANAGEMENT_TEAM)
        context["team_directory"] = {
            "summary": {
                "total_experience_years": total_exp,
                "avg_experience_years": round(total_exp / len(data.MANAGEMENT_TEAM), 1),
                "departments_count": len(data.DEPARTMENT_HEADS),
            },
            "executives": data.MANAGEMENT_TEAM,
        }
        return context


class ManagementBoardView(BaseCompanyView):
    template_name = "company/management_board.html"
    active_page = "management"
    active_subpage = "board"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["team"] = data.MANAGEMENT_TEAM
        return context


class ManagementDepartmentsView(BaseCompanyView):
    template_name = "company/management_departments.html"
    active_page = "management"
    active_subpage = "departments"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["departments"] = data.DEPARTMENT_HEADS
        return context


# --- 4. Про компанію та підрозділи ---


class AboutView(BaseCompanyView):
    template_name = "about.html"
    active_page = "about"
    active_subpage = "overview"


class AboutHistoryView(BaseCompanyView):
    template_name = "company/about_history.html"
    active_page = "about"
    active_subpage = "history"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["history"] = data.COMPANY_HISTORY
        return context


class AboutMissionView(BaseCompanyView):
    template_name = "company/about_mission.html"
    active_page = "about"
    active_subpage = "mission"


class AboutCareersView(BaseCompanyView):
    template_name = "company/about_careers.html"
    active_page = "about"
    active_subpage = "careers"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["vacancies"] = data.VACANCIES
        return context


# --- 5. Контакти та підрозділи ---


class ContactsView(BaseCompanyView):
    template_name = "contacts.html"
    active_page = "contacts"
    active_subpage = "overview"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["offices"] = data.OFFICES
        return context


class ContactsOfficesView(BaseCompanyView):
    template_name = "company/contacts_offices.html"
    active_page = "contacts"
    active_subpage = "offices"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["offices"] = data.OFFICES
        return context


class ContactsSupportView(BaseCompanyView):
    template_name = "company/contacts_support.html"
    active_page = "contacts"
    active_subpage = "support"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["channels"] = data.SUPPORT_CHANNELS
        return context


class ContactsFeedbackView(BaseCompanyView):
    template_name = "company/contacts_feedback.html"
    active_page = "contacts"
    active_subpage = "feedback"


class CustomNotFoundView(BaseCompanyView):
    """Відображає кастомну сторінку 404 для неіснуючих розділів."""

    template_name = "404.html"
    active_page = "not-found"

    def get(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        context = self.get_context_data(requested_path=request.path, **kwargs)
        return self.render_to_response(context, status=404)


class ServiceListView(ListView):
    """Посторінкове виведення каталогу послуг (25 елементів на сторінку)."""

    model = Service
    template_name = "company/services.html"
    context_object_name = "services"
    paginate_by = 25
    ordering = ["id"]

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["company_name"] = data.COMPANY_NAME
        context["company_profile"] = data.COMPANY_PROFILE
        context["active_page"] = "services"
        context["current_user"] = self.request.session.get("auth_user")
        return context


class CustomAdminPanelView(BaseCompanyView):
    """Кастомна адмін-панель (CRUD) для всіх 5 моделей бази даних компанії."""

    template_name = "company/custom_admin.html"
    active_page = "custom-admin"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["departments"] = Department.objects.prefetch_related("employees").all().order_by("id")
        context["employees"] = Employee.objects.select_related("department").all().order_by("id")
        context["news_articles"] = NewsArticle.objects.all().order_by("-published_at", "-id")
        context["offices"] = Office.objects.all().order_by("id")
        context["vacancies"] = Vacancy.objects.all().order_by("id")
        context["news_categories"] = NewsArticle.Category.choices
        return context

    def post(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        action = request.POST.get("action", "")

        try:
            # --- ВІДДІЛИ ---
            if action == "create_department":
                name = request.POST.get("name", "").strip()
                raw_slug = request.POST.get("slug", "").strip() or slugify(name) or f"dept-{Department.objects.count() + 1}"
                Department.objects.create(
                    name=name,
                    slug=raw_slug,
                    head_name=request.POST.get("head_name", "").strip(),
                    team_size=int(request.POST.get("team_size") or 1),
                    focus=request.POST.get("focus", "").strip(),
                )
                messages.success(request, f"Відділ «{name}» успішно додано!")

            elif action == "update_department":
                dept = get_object_or_404(Department, id=request.POST.get("department_id"))
                dept.name = request.POST.get("name", "").strip()
                dept.slug = request.POST.get("slug", "").strip() or dept.slug
                dept.head_name = request.POST.get("head_name", "").strip()
                dept.team_size = int(request.POST.get("team_size") or 1)
                dept.focus = request.POST.get("focus", "").strip()
                dept.save()
                messages.success(request, f"Відділ «{dept.name}» оновлено!")

            elif action == "delete_department":
                dept = get_object_or_404(Department, id=request.POST.get("department_id"))
                name = dept.name
                dept.delete()
                messages.success(request, f"Відділ «{name}» видалено.")

            # --- СПІВРОБІТНИКИ ---
            elif action == "create_employee":
                dept_id = request.POST.get("department_id") or None
                dept = get_object_or_404(Department, id=dept_id) if dept_id else None
                emp = Employee.objects.create(
                    full_name=request.POST.get("full_name", "").strip(),
                    role=request.POST.get("role", "").strip(),
                    department=dept,
                    experience_years=int(request.POST.get("experience_years") or 0),
                    bio=request.POST.get("bio", "").strip(),
                )
                messages.success(request, f"Співробітника «{emp.full_name}» успішно додано!")

            elif action == "update_employee":
                emp = get_object_or_404(Employee, id=request.POST.get("employee_id"))
                dept_id = request.POST.get("department_id") or None
                emp.full_name = request.POST.get("full_name", "").strip()
                emp.role = request.POST.get("role", "").strip()
                emp.department = get_object_or_404(Department, id=dept_id) if dept_id else None
                emp.experience_years = int(request.POST.get("experience_years") or 0)
                emp.bio = request.POST.get("bio", "").strip()
                emp.save()
                messages.success(request, f"Дані співробітника «{emp.full_name}» оновлено!")

            elif action == "delete_employee":
                emp = get_object_or_404(Employee, id=request.POST.get("employee_id"))
                name = emp.full_name
                emp.delete()
                messages.success(request, f"Співробітника «{name}» видалено.")

            # --- НОВИНИ ---
            elif action == "create_news":
                pub = request.POST.get("published_at") or date.today().isoformat()
                article = NewsArticle.objects.create(
                    title=request.POST.get("title", "").strip(),
                    category=request.POST.get("category", NewsArticle.Category.RELEASES),
                    summary=request.POST.get("summary", "").strip(),
                    published_at=pub,
                    is_featured=request.POST.get("is_featured") == "on",
                )
                messages.success(request, f"Новину «{article.title}» опубліковано!")

            elif action == "delete_news":
                article = get_object_or_404(NewsArticle, id=request.POST.get("news_id"))
                title = article.title
                article.delete()
                messages.success(request, f"Новину «{title}» видалено.")

            # --- ОФІСИ ---
            elif action == "create_office":
                office = Office.objects.create(
                    city=request.POST.get("city", "").strip(),
                    address=request.POST.get("address", "").strip(),
                    phone=request.POST.get("phone", "").strip(),
                    email=request.POST.get("email", "").strip(),
                    working_hours=request.POST.get("working_hours", "").strip(),
                )
                messages.success(request, f"Офіс «{office.city}» додано!")

            elif action == "delete_office":
                office = get_object_or_404(Office, id=request.POST.get("office_id"))
                city = office.city
                office.delete()
                messages.success(request, f"Офіс «{city}» видалено.")

            # --- ВАКАНСІЇ ---
            elif action == "create_vacancy":
                salary_raw = request.POST.get("salary_usd", "").strip()
                vacancy = Vacancy.objects.create(
                    title=request.POST.get("title", "").strip(),
                    location=request.POST.get("location", "").strip(),
                    tech_stack=request.POST.get("tech_stack", "").strip(),
                    salary_usd=int(salary_raw) if salary_raw else None,
                    is_open=request.POST.get("is_open") == "on",
                )
                messages.success(request, f"Вакансію «{vacancy.title}» створено!")

            elif action == "toggle_vacancy":
                vacancy = get_object_or_404(Vacancy, id=request.POST.get("vacancy_id"))
                vacancy.is_open = not vacancy.is_open
                vacancy.save()
                status_text = "відкрито" if vacancy.is_open else "закрито"
                messages.success(request, f"Вакансію «{vacancy.title}» {status_text}.")

            elif action == "delete_vacancy":
                vacancy = get_object_or_404(Vacancy, id=request.POST.get("vacancy_id"))
                title = vacancy.title
                vacancy.delete()
                messages.success(request, f"Вакансію «{title}» видалено.")

        except Exception as exc:
            messages.error(request, f"Помилка виконання операції: {exc}")

        return redirect("custom-admin")
