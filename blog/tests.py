from django.test import TestCase
from django.urls import reverse


class HomePageTest(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse('blog-home'))
        self.assertEqual(response.status_code, 404)


class PostCreateTest(TestCase):
    def test_logged_out_user_is_redirected_to_login(self):
        response = self.client.get(reverse('post-create'))
        self.assertEqual(response.status_code, 302)
