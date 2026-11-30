import django
from django.test import SimpleTestCase


class EnvironmentLtsTests(SimpleTestCase):
    """
    Environment upgrade tests (TDD RED -> GREEN).

    test_django_lts_version:
            -> project must run on a Django LTS release
            -> Django 5.2 LTS (security support until April 2028)
            -> old Django 3.2 is end-of-life

    test_allauth_account_middleware_installed:
            -> django-allauth (0.56 and later) requires
            AccountMiddleware in settings.MIDDLEWARE
    """

    def test_django_lts_version(self):
        """testing django lts version (5.2 LTS or later)"""
        self.assertGreaterEqual(django.VERSION[:2], (5, 2))

    def test_allauth_account_middleware_installed(self):
        """testing allauth AccountMiddleware installed"""
        from django.conf import settings

        self.assertIn(
            "allauth.account.middleware.AccountMiddleware",
            settings.MIDDLEWARE,
        )
