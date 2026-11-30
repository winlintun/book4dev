from django.test import TestCase
from django.urls import reverse, resolve
from .models import Book, BookReview
from django.contrib.auth.models import User
from tags.models import Tag
from .views import home, book_detail


class BookModelTests(TestCase):
    """book model test class"""

    def setUp(self):
        url = reverse("book:home")
        self.response = self.client.get(url)

        self.user = User.objects.create_user(
            username="testuser", password="testpass123", email="test@gmail.com"
        )
        self.book = Book.objects.create(
            title="a bit of python",
            slug="a-bit-of-python",
            user=self.user,
            description="some message",
        )

    def test_create_book(self):
        """testing create book"""
        self.assertEqual(self.book.title, "a bit of python")
        self.assertEqual(self.book.user, self.user)
        self.assertEqual(self.book.description, "some message")

    def test_book_home_view(self):
        """testing book home view"""
        self.assertEqual(self.response.status_code, 200)
        self.assertTemplateUsed(self.response, "book/home.html")
        self.assertContains(self.response, "Book4Developer")
        self.assertNotContains(self.response, "Hi there! I should not be in page")

    def test_book_home_function(self):
        """testing book home view function"""
        view = resolve("/")
        self.assertEqual(view.func.__name__, home.__name__)

    def test_book_detail_view(self):
        """testing book detail templae and function"""
        url = reverse("book:book_detail", args=[self.book.slug])
        response = self.client.get(url)
        view = resolve("/a-bit-of-python")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(view.func.__name__, book_detail.__name__)

    def test_book_upload_view_url(self):
        """testing book upload view"""
        url = reverse("book:book_upload", args=[self.user.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_book_user_profile_url(self):
        """testing book user profile view"""
        url = reverse("book:book_user_profile", args=[self.user.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)


class HomeDesignTests(TestCase):
    """
    Home page design contract tests (TDD RED -> GREEN).

    design rules (frontend discipline):
    -> centered full-bleed hero only (no 50/50 split)
    -> max 2 font families (Fraunces + Inter)
    -> tags use a single accent style (no rainbow buttons)
    -> counts render with tabular numerals
    -> no placeholder footer text
    """

    def setUp(self):
        self.user = User.objects.create_user(
            username="designtester", password="testpass123", email="design@gmail.com"
        )
        self.tag = Tag.objects.create(name="python")
        self.book = Book.objects.create(
            title="design test book",
            slug="design-test-book",
            user=self.user,
            description="some message",
        )
        self.book.tags.add(self.tag)
        url = reverse("book:home")
        self.response = self.client.get(url)

    def test_home_hero_is_centered(self):
        """testing centered hero (hero--center)"""
        self.assertContains(self.response, "hero--center")

    def test_base_loads_two_font_families(self):
        """testing google fonts (Fraunces + Inter) loaded"""
        self.assertContains(self.response, "fonts.googleapis.com")
        self.assertContains(self.response, "Fraunces")
        self.assertContains(self.response, "Inter")

    def test_navbar_brand_class(self):
        """testing styled navbar brand"""
        self.assertContains(self.response, "b4d-brand")

    def test_footer_is_not_placeholder(self):
        """testing footer has no bootstrap placeholder text"""
        self.assertNotContains(self.response, "Company, Inc")

    def test_tag_buttons_single_accent(self):
        """testing tags use single accent (no rainbow buttons)"""
        self.assertNotContains(self.response, "btn-warning")
        self.assertContains(self.response, "b4d-tag")

    def test_counts_use_tabular_nums(self):
        """testing tag counts use tabular numerals"""
        self.assertContains(self.response, "num-tabular")
