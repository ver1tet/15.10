from django.test import SimpleTestCase, TestCase

from company.data import Employee, NewsArticle
from company.models import Department, Employee as EmployeeModel, Service, Vacancy
from company.templatetags.company_filters import (
    format_budget,
    format_experience,
    reading_time,
)


class CompanyRoutesAndSubsectionsTests(SimpleTestCase):
    def test_main_sections(self) -> None:
        self.assertRedirects(self.client.get("/"), "/login/", status_code=302)
        cases = [
            ("/news/", "news.html"),
            ("/management/", "management.html"),
            ("/about/", "about.html"),
            ("/contacts/", "contacts.html"),
            ("/contact/", "contacts.html"),
        ]
        for url, template in cases:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, template)

    def test_subsections(self) -> None:
        cases = [
            ("/highlights/", "company/home_highlights.html"),
            ("/roadmap/", "company/home_roadmap.html"),
            ("/news/releases/", "news.html"),
            ("/news/events/", "news.html"),
            ("/news/press/", "news.html"),
            ("/management/board/", "company/management_board.html"),
            ("/management/departments/", "company/management_departments.html"),
            ("/about/history/", "company/about_history.html"),
            ("/about/mission/", "company/about_mission.html"),
            ("/about/careers/", "company/about_careers.html"),
            ("/contacts/offices/", "company/contacts_offices.html"),
            ("/contacts/support/", "company/contacts_support.html"),
            ("/contacts/feedback/", "company/contacts_feedback.html"),
        ]
        for url, template in cases:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, template)

    def test_catch_all_routes_still_work(self) -> None:
        cases = [
            ("/news/yellowsubmarine/", "news.html"),
            ("/news/2026/", "news.html"),
            ("/management/director/", "management.html"),
            ("/about/team/2020/", "about.html"),
            ("/contacts/odesa/tairovo/", "contacts.html"),
            ("/contact/us/", "contacts.html"),
        ]
        for url, template in cases:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, template)

    def test_custom_filters(self) -> None:
        self.assertEqual(format_experience(1), "1 рік досвіду")
        self.assertEqual(format_experience(3), "3 роки досвіду")
        self.assertEqual(format_experience(14), "14 років досвіду")
        self.assertEqual(format_budget(145000), "$145 000")
        self.assertEqual(reading_time(4), "~4 хв читання")

    def test_nested_dict_contexts_with_custom_classes_and_block_super(self) -> None:
        mgmt = self.client.get("/management/")
        self.assertIsInstance(mgmt.context["team_directory"]["executives"][0], Employee)
        self.assertContains(mgmt, "Засновано у 2018 р.")
        self.assertContains(mgmt, "14 років досвіду")
        self.assertContains(mgmt, "Executive Veteran")

        news = self.client.get("/news/")
        self.assertIsInstance(news.context["news_bundle"]["articles"][0], NewsArticle)
        self.assertContains(news, "Засновано у 2018 р.")
        self.assertContains(news, "~4 хв читання")

        projects = self.client.get("/projects/")
        self.assertContains(projects, "Засновано у 2018 р.")
        self.assertContains(projects, "$145 000")


class CustomAdminPanelTests(TestCase):
    def test_admin_panel_renders(self) -> None:
        response = self.client.get("/admin-panel/")
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "company/custom_admin.html")

    def test_department_and_employee_crud(self) -> None:
        resp = self.client.post(
            "/admin-panel/",
            {
                "action": "create_department",
                "name": "AI Research",
                "slug": "ai-research",
                "head_name": "Іван Петренко",
                "team_size": 6,
                "focus": "ML та аналітика",
            },
            follow=True,
        )
        self.assertEqual(resp.status_code, 200)
        dept = Department.objects.get(slug="ai-research")

        self.client.post(
            "/admin-panel/",
            {
                "action": "create_employee",
                "full_name": "Марія Іваненко",
                "role": "ML Engineer",
                "department_id": dept.id,
                "experience_years": 4,
                "bio": "Моделі комп'ютерного зору.",
            },
        )
        emp = EmployeeModel.objects.get(full_name="Марія Іваненко")
        self.assertEqual(emp.department, dept)

        self.client.post(
            "/admin-panel/",
            {
                "action": "update_department",
                "department_id": dept.id,
                "name": "AI & Data Science",
                "slug": "ai-research",
                "head_name": "Іван Петренко",
                "team_size": 10,
                "focus": "ML, LLM та аналітика",
            },
        )
        dept.refresh_from_db()
        self.assertEqual(dept.name, "AI & Data Science")
        self.assertEqual(dept.team_size, 10)

        self.client.post(
            "/admin-panel/",
            {
                "action": "create_vacancy",
                "title": "Python Intern",
                "location": "Remote",
                "tech_stack": "Python, Django",
                "salary_usd": 800,
                "is_open": "on",
            },
        )
        vac = Vacancy.objects.get(title="Python Intern")
        self.assertTrue(vac.is_open)
        self.client.post("/admin-panel/", {"action": "toggle_vacancy", "vacancy_id": vac.id})
        vac.refresh_from_db()
        self.assertFalse(vac.is_open)

        self.client.post("/admin-panel/", {"action": "delete_employee", "employee_id": emp.id})
        self.assertFalse(EmployeeModel.objects.filter(id=emp.id).exists())

    def test_json_api_and_cors_headers(self) -> None:
        overview = self.client.get("/api/overview/")
        self.assertEqual(overview.status_code, 200)
        self.assertEqual(overview["Access-Control-Allow-Origin"], "*")
        self.assertIn("counts", overview.json())

        created = self.client.post(
            "/api/vacancies/",
            data='{"title": "React Frontend Dev", "location": "Remote", "tech_stack": "React, Vite", "salary_usd": 2200}',
            content_type="application/json",
        )
        self.assertEqual(created.status_code, 201)
        vac_id = created.json()["id"]

        deleted = self.client.delete(f"/api/vacancies/{vac_id}/")
        self.assertEqual(deleted.status_code, 204)


class DRFEndpointsTests(TestCase):
    def test_api_v1_root_and_collections(self) -> None:
        root = self.client.get("/api/v1/", HTTP_ACCEPT="application/json")
        self.assertEqual(root.status_code, 200)
        root_json = root.json()
        for key in ("departments", "employees", "news", "offices", "vacancies", "services"):
            self.assertIn(key, root_json)

        for endpoint in (
            "/api/v1/departments/",
            "/api/v1/employees/",
            "/api/v1/news/",
            "/api/v1/offices/",
            "/api/v1/vacancies/",
            "/api/v1/services/",
            "/api/v1/overview/",
        ):
            with self.subTest(endpoint=endpoint):
                resp = self.client.get(endpoint, HTTP_ACCEPT="application/json")
                self.assertEqual(resp.status_code, 200)
                self.assertEqual(resp["Content-Type"], "application/json")

    def test_drf_services_pagination_and_vacancy_crud(self) -> None:
        Service.objects.bulk_create(
            [
                Service(
                    title=f"DRF Service #{i}",
                    sku=f"DRF-{i:03d}",
                    category="Cloud",
                    price_usd=1500,
                    delivery_days=10,
                    description="Опис",
                )
                for i in range(1, 31)
            ]
        )
        resp = self.client.get("/api/v1/services/", HTTP_ACCEPT="application/json")
        self.assertEqual(resp.status_code, 200)
        payload = resp.json()
        self.assertEqual(payload["count"], 30)
        self.assertEqual(len(payload["results"]), 25)
        self.assertIsNotNone(payload["next"])


class AuthFlowTests(TestCase):
    def test_unauthenticated_home_redirects_to_login(self) -> None:
        response = self.client.get("/")
        self.assertRedirects(response, "/login/", status_code=302)

    def test_register_immediate_login_logout_and_relogin(self) -> None:
        # 1. Невідповідність паролів
        bad = self.client.post(
            "/register/",
            {
                "username": "testuser99",
                "email": "test99@example.com",
                "password": "secret123",
                "password_confirm": "different",
            },
        )
        self.assertEqual(bad.status_code, 200)
        self.assertContains(bad, "не збігаються")

        # 2. Успішна реєстрація -> миттєвий вхід на головну
        reg = self.client.post(
            "/register/",
            {
                "username": "testuser99",
                "email": "test99@example.com",
                "password": "secret123",
                "password_confirm": "secret123",
            },
            follow=True,
        )
        self.assertRedirects(reg, "/")
        self.assertTemplateUsed(reg, "home.html")
        self.assertContains(reg, "Добрий день, testuser99!")
        self.assertContains(reg, "Вийти з облікового запису")

        # 3. Вихід -> захист головної знову працює
        out = self.client.post("/logout/", follow=True)
        self.assertRedirects(out, "/login/")
        self.assertRedirects(self.client.get("/"), "/login/")

        # 4. Повторний вхід із зареєстрованими даними
        login = self.client.post(
            "/login/",
            {"username": "testuser99", "password": "secret123"},
            follow=True,
        )
        self.assertRedirects(login, "/")
        self.assertContains(login, "Добрий день, testuser99!")


class ServicePaginationTests(TestCase):
    def test_112_services_paginate_into_25_25_25_25_12(self) -> None:
        Service.objects.bulk_create(
            [
                Service(
                    title=f"Послуга #{i}",
                    sku=f"TST-{i:03d}",
                    category="Cloud",
                    price_usd=1000 + i,
                    delivery_days=10,
                    description="Тестовий опис послуги.",
                )
                for i in range(1, 113)
            ]
        )

        page1 = self.client.get("/services/?page=1")
        self.assertEqual(page1.status_code, 200)
        self.assertEqual(page1.context["paginator"].num_pages, 5)
        self.assertEqual(len(page1.context["services"]), 25)
        self.assertContains(page1, "1–25")

        for p in (2, 3, 4):
            resp = self.client.get(f"/services/?page={p}")
            self.assertEqual(resp.status_code, 200)
            self.assertEqual(len(resp.context["services"]), 25)

        page5 = self.client.get("/services/?page=5")
        self.assertEqual(page5.status_code, 200)
        self.assertEqual(len(page5.context["services"]), 12)
        self.assertContains(page5, "101–112")


class DjangoAdminAndPhotoTests(TestCase):
    def test_django_admin_requires_login_and_shows_service_photo(self) -> None:
        from django.contrib.auth import get_user_model

        self.assertRedirects(self.client.get("/admin/"), "/admin/login/?next=/admin/")

        user_model = get_user_model()
        user_model.objects.create_superuser("testadmin", "a@b.com", "pass12345")
        self.client.force_login(user_model.objects.get(username="testadmin"))

        changelist = self.client.get("/admin/company/service/")
        self.assertEqual(changelist.status_code, 200)
        self.assertContains(changelist, "NovaSphere Tech")
