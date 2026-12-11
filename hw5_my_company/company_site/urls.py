from django.urls import include, path, re_path
from django.views.generic import RedirectView

from company.views import CustomNotFoundView

urlpatterns = [
    path("", include("company.urls")),
    path("", include("portfolio.urls")),
    # Переадресації для типових аліасів
    path("team/", RedirectView.as_view(pattern_name="management", permanent=False)),
    path("blog/", RedirectView.as_view(pattern_name="news", permanent=False)),
    # Кастомна сторінка 404 для всіх інших неіснуючих розділів
    re_path(r"^(?!static/).*$", CustomNotFoundView.as_view(), name="not-found"),
]

handler404 = CustomNotFoundView.as_view()
