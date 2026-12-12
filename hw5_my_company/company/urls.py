from django.urls import path

from . import api_views, views

urlpatterns = [
    # JSON API для React-клієнта
    path("api/overview/", api_views.api_overview, name="api-overview"),
    path("api/vacancies/", api_views.api_vacancies, name="api-vacancies"),
    path("api/vacancies/<int:pk>/", api_views.api_vacancy_detail, name="api-vacancy-detail"),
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
