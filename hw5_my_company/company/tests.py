from django.test import SimpleTestCase

from company.data import Employee, NewsArticle
from company.templatetags.company_filters import (
    format_budget,
    format_experience,
    reading_time,
)


class CompanyRoutesAndSubsectionsTests(SimpleTestCase):
    def test_main_sections(self) -> None:
        cases = [
            ("/", "home.html"),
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
