from django.test import TestCase
from django.urls import reverse

from django.contrib.auth.models import User


class AuthFlowTests(TestCase):
    def test_registration_creates_user_and_logs_in(self):
        response = self.client.post(
            reverse("register"),
            data={
                "username": "newuser",
                "email": "newuser@example.com",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )
        self.assertRedirects(response, reverse("dashboard"))
        self.assertTrue(User.objects.filter(username="newuser").exists())
        self.assertEqual(int(self.client.session["_auth_user_id"]), User.objects.get(username="newuser").id)

    def test_registration_rejects_duplicate_email(self):
        User.objects.create_user(username="first", email="test@example.com", password="StrongPass123!")
        response = self.client.post(
            reverse("register"),
            data={
                "username": "second",
                "email": "TEST@example.com",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "An account with this email already exists.")
        self.assertFalse(User.objects.filter(username="second").exists())

    def test_login_authenticates_and_redirects(self):
        User.objects.create_user(username="member", email="member@example.com", password="StrongPass123!")
        response = self.client.post(
            reverse("login"),
            data={"username": "member", "password": "StrongPass123!"},
        )
        self.assertRedirects(response, reverse("dashboard"))
        self.assertEqual(int(self.client.session["_auth_user_id"]), User.objects.get(username="member").id)
