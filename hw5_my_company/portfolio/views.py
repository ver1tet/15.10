from typing import Any

from company.views import BaseCompanyView

from .data import PROJECTS


class ProjectListView(BaseCompanyView):
    template_name = "portfolio/projects.html"
    active_page = "projects"
    active_subpage = "all"
    category_filter: str | None = None
    section_title = "Наші проєкти та кейси"
    section_subtitle = "Реалізовані платформи у сферах Cloud, FinTech та AI-аналітики."

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        if self.category_filter:
            items = [p for p in PROJECTS if p["category"] == self.category_filter]
        else:
            items = PROJECTS
        context["projects"] = items
        context["section_title"] = self.section_title
        context["section_subtitle"] = self.section_subtitle
        return context


class CloudProjectsView(ProjectListView):
    active_subpage = "cloud"
    category_filter = "cloud"
    section_title = "Cloud & DevOps проєкти"
    section_subtitle = "Хмарна інфраструктура, моніторинг та високонавантажені портали."


class FintechProjectsView(ProjectListView):
    active_subpage = "fintech"
    category_filter = "fintech"
    section_title = "FinTech проєкти"
    section_subtitle = "Захищені платіжні API та системи антифроду."


class AiProjectsView(ProjectListView):
    active_subpage = "ai"
    category_filter = "ai"
    section_title = "AI & Analytics проєкти"
    section_subtitle = "Аналітика даних і прогнозування інцидентів у реальному часі."
