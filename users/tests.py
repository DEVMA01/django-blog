from django.test import TestCase
from django.contrib.auth.models import User

from .models import Profile


class ProfileSignalTests(TestCase):
    def test_profile_is_created_with_new_user(self):
        user = User.objects.create_user(
            username='testuser', password='testpass123')
        self.assertTrue(Profile.objects.filter(user=user).exists())
