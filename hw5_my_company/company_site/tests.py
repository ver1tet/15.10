from django.test import SimpleTestCase


class CompanyRoutesTests(SimpleTestCase):
    def test_base_routes(self) -> None:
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

    def test_catch_all_routes(self) -> None:
        cases = [
            ("/news/yellowsubmarine/", "news.html"),
            ("/news/2026/", "news.html"),
            ("/news/last-article/", "news.html"),
            ("/management/director/", "management.html"),
            ("/management/ceo/bio/", "management.html"),
            ("/about/history/", "about.html"),
            ("/about/team/2020/", "about.html"),
            ("/about/our-story/1991/", "about.html"),
            ("/contacts/map/", "contacts.html"),
            ("/contacts/odesa/tairovo/", "contacts.html"),
            ("/contact/us/", "contacts.html"),
        ]
        for url, template in cases:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, template)

    def test_catch_all_without_trailing_slash_redirects_to_section(self) -> None:
        response = self.client.get("/news/yellowsubmarine", follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "news.html")
