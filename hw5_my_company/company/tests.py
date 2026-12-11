from django.test import SimpleTestCase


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
