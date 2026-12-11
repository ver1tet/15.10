from django.test import SimpleTestCase


class PortfolioAndErrorsTests(SimpleTestCase):
    def test_portfolio_routes(self) -> None:
        for url in [
            "/projects/",
            "/projects/cloud/",
            "/projects/fintech/",
            "/projects/ai/",
            "/projects/unknown-slug/",
        ]:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, "portfolio/projects.html")

    def test_alias_redirects(self) -> None:
        self.assertRedirects(self.client.get("/team/"), "/management/", status_code=302)
        self.assertRedirects(self.client.get("/blog/"), "/news/", status_code=302)

    def test_custom_404_page_for_unknown_section(self) -> None:
        response = self.client.get("/nonexistent-section/something/")
        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, "404.html")
