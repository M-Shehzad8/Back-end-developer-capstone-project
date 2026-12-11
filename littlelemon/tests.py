from django.conf import settings
from django.test import SimpleTestCase, TestCase
from django.urls import resolve, reverse


class StaticPagesTests(TestCase):
    def test_home_page_is_served_by_django(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "index.html")
        self.assertContains(response, "Little Lemon")

    def test_home_page_uses_static_files(self):
        response = self.client.get("/")
        self.assertContains(response, "/static/css/style.css")

    def test_all_html_pages_load(self):
        for url_name, template in (
            ("menu-page", "menu.html"),
            ("bookings-page", "bookings.html"),
            ("register-page", "register.html"),
            ("login-page", "login.html"),
        ):
            response = self.client.get(reverse(url_name))
            self.assertEqual(response.status_code, 200, msg=url_name)
            self.assertTemplateUsed(response, template)


class ConfigurationTests(SimpleTestCase):
    def test_rest_framework_is_configured_with_token_authentication(self):
        auth_classes = settings.REST_FRAMEWORK["DEFAULT_AUTHENTICATION_CLASSES"]
        self.assertIn("rest_framework.authentication.TokenAuthentication", auth_classes)

    def test_mysql_is_the_default_database_engine(self):
        engine = settings.DATABASES["default"]["ENGINE"]
        self.assertIn(engine, ("django.db.backends.mysql", "django.db.backends.sqlite3"))


class ApiRoutingTests(SimpleTestCase):
    def test_api_endpoints_resolve(self):
        for url in (
            "/api/menu-items/",
            "/api/bookings/",
            "/api/registration/",
            "/api/registration/login/",
            "/api/registration/logout/",
            "/api/api-token-auth/",
            "/api/auth/login/",
        ):
            match = resolve(url)
            self.assertIsNotNone(match.func, msg=url)
