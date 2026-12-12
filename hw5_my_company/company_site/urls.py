from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.generic import RedirectView

from company.views import CustomNotFoundView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("company.urls")),
    path("", include("portfolio.urls")),
    # Переадресації для типових аліасів
    path("team/", RedirectView.as_view(pattern_name="management", permanent=False)),
    path("blog/", RedirectView.as_view(pattern_name="news", permanent=False)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Кастомна сторінка 404 для всіх інших неіснуючих розділів
urlpatterns += [
    re_path(r"^(?!static/|media/).*$", CustomNotFoundView.as_view(), name="not-found"),
]

handler404 = CustomNotFoundView.as_view()
