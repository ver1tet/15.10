from typing import Any

from django.views.generic import TemplateView

from . import data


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
        return context


# --- 1. Головна та підрозділи ---


class HomeView(BaseCompanyView):
    template_name = "home.html"
    active_page = "home"
    active_subpage = "overview"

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

    def get(self, request, *args: Any, **kwargs: Any):
        context = self.get_context_data(requested_path=request.path, **kwargs)
        return self.render_to_response(context, status=404)
