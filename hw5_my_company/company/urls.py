from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import api_views, views

api_v1_router = DefaultRouter()
api_v1_router.register(r"departments", api_views.DepartmentViewSet, basename="api-department")
api_v1_router.register(r"employees", api_views.EmployeeViewSet, basename="api-employee")
api_v1_router.register(r"news", api_views.NewsArticleViewSet, basename="api-news")
api_v1_router.register(r"offices", api_views.OfficeViewSet, basename="api-office")
api_v1_router.register(r"vacancies", api_views.VacancyViewSet, basename="api-vacancy")
api_v1_router.register(r"services", api_views.ServiceViewSet, basename="api-service")

urlpatterns = [
    # Версіоноване REST API (Django REST Framework, Browsable API)
    path("api/v1/", include(api_v1_router.urls)),
    path("api/v1/overview/", api_views.CompanyOverviewAPIView.as_view(), name="api-v1-overview"),
    # Сумісні короткі аліаси для React-клієнта (hw6_react_client)
    path("api/overview/", api_views.CompanyOverviewAPIView.as_view(), name="api-overview"),
    path(
        "api/vacancies/",
        api_views.VacancyViewSet.as_view({"get": "list", "post": "create"}),
        name="api-vacancies",
    ),
    path(
        "api/vacancies/<int:pk>/",
        api_views.VacancyViewSet.as_view(
            {"get": "retrieve", "put": "update", "patch": "partial_update", "delete": "destroy"}
        ),
        name="api-vacancy-detail",
    ),
    # Авторизація та реєстрація (в пам'яті)
    path("login/", views.LoginView.as_view(), name="login"),
    path("register/", views.RegisterView.as_view(), name="register"),
    path("logout/", views.LogoutView.as_view(), name="logout"),
    # 1. Головна та підрозділи
    path("", views.HomeView.as_view(), name="home"),
    path("highlights/", views.HomeHighlightsView.as_view(), name="home-highlights"),
    path("roadmap/", views.HomeRoadmapView.as_view(), name="home-roadmap"),
    # 2. Новини та підрозділи
    path("news/", views.NewsListView.as_view(), name="news"),
    path("news/releases/", views.NewsReleasesView.as_view(), name="news-releases"),
    path("news/events/", views.NewsEventsView.as_view(), name="news-events"),
    path("news/press/", views.NewsPressView.as_view(), name="news-press"),
    # 3. Керівництво та підрозділи
    path("management/", views.ManagementView.as_view(), name="management"),
    path("management/board/", views.ManagementBoardView.as_view(), name="management-board"),
    path(
        "management/departments/",
        views.ManagementDepartmentsView.as_view(),
        name="management-departments",
    ),
    # 4. Про компанію та підрозділи
    path("about/", views.AboutView.as_view(), name="about"),
    path("about/history/", views.AboutHistoryView.as_view(), name="about-history"),
    path("about/mission/", views.AboutMissionView.as_view(), name="about-mission"),
    path("about/careers/", views.AboutCareersView.as_view(), name="about-careers"),
    # 5. Контакти та підрозділи
    path("contacts/", views.ContactsView.as_view(), name="contacts"),
    path("contact/", views.ContactsView.as_view(), name="contact-alt"),
    path("contacts/offices/", views.ContactsOfficesView.as_view(), name="contacts-offices"),
    path("contacts/support/", views.ContactsSupportView.as_view(), name="contacts-support"),
    path("contacts/feedback/", views.ContactsFeedbackView.as_view(), name="contacts-feedback"),
    # Каталог послуг із пагінацією (25 на сторінку)
    path("services/", views.ServiceListView.as_view(), name="services"),
    # Кастомна адмін-панель (CRUD для всіх 5 моделей БД)
    path("admin-panel/", views.CustomAdminPanelView.as_view(), name="custom-admin"),
    # Catch-all для «сміттєвих» адрес у кожному розділі (завжди в кінці!)
    path("news/<path:_>/", views.NewsListView.as_view(), name="news-catchall"),
    path("management/<path:_>/", views.ManagementView.as_view(), name="mgmt-catchall"),
    path("about/<path:_>/", views.AboutView.as_view(), name="about-catchall"),
    path("contacts/<path:_>/", views.ContactsView.as_view(), name="contacts-catchall"),
    path("contact/<path:_>/", views.ContactsView.as_view(), name="contact-alt-catchall"),
]
