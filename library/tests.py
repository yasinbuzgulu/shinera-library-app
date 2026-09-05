from django.contrib.auth import get_user_model
from django.test import override_settings
from django_tenants.test.cases import TenantTestCase
from django_tenants.test.client import TenantClient

from users.models import ThemePreference
from .models import Book, BookImage


@override_settings(DEBUG=False)
class AuthenticatedHomeTests(TenantTestCase):
    def setUp(self):
        self.client = TenantClient(self.tenant)
        self.user = get_user_model().objects.create_user(
            username='reader', password='test-reader-password',
        )

    def test_anonymous_home_redirects_to_login(self):
        response = self.client.get('/')
        self.assertRedirects(response, '/accounts/login/?next=/')

    def test_home_after_login_without_theme_preference(self):
        response = self.client.post('/accounts/login/', {
            'username': 'reader',
            'password': 'test-reader-password',
            'next': '/',
        }, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'No books found.')
        self.assertEqual(response.context['theme_mode'], 'system')

    def test_home_with_saved_theme_and_book_image(self):
        ThemePreference.objects.create(user=self.user, theme_mode='dark')
        book = Book.objects.create(title='Migration check', author='Reader')
        BookImage.objects.create(book=book, image='book_images/test.jpg', position=1)
        self.client.force_login(self.user)

        response = self.client.get('/')

        self.assertContains(response, 'Migration check')
        self.assertContains(response, 'book_images/test.jpg')
        self.assertEqual(response.context['theme_mode'], 'dark')
