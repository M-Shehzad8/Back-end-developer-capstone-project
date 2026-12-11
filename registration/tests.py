from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from .models import Registration


class RegistrationAPITests(APITestCase):
    valid_payload = {
        "username": "newuser",
        "email": "newuser@example.com",
        "password": "strongpass123",
    }

    def test_register_creates_user_profile_and_token(self):
        response = self.client.post("/api/registration/", self.valid_payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        user = User.objects.get(username="newuser")
        self.assertTrue(user.check_password("strongpass123"))
        self.assertEqual(user.email, "newuser@example.com")
        self.assertTrue(Registration.objects.filter(user=user).exists())

        # A token is returned immediately so the client can call the API.
        self.assertIn("token", response.data)
        self.assertEqual(response.data["token"], Token.objects.get(user=user).key)

    def test_registration_rejects_duplicate_username(self):
        User.objects.create_user(username="newuser", password="something123")
        response = self.client.post("/api/registration/", self.valid_payload)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("username", response.data)

    def test_registration_rejects_duplicate_email(self):
        User.objects.create_user(username="someone", email="newuser@example.com", password="x")
        response = self.client.post("/api/registration/", self.valid_payload)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("email", response.data)

    def test_registration_requires_password(self):
        payload = dict(self.valid_payload)
        payload.pop("password")
        response = self.client.post("/api/registration/", payload)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("password", response.data)

    def test_login_returns_token(self):
        User.objects.create_user(username="loginuser", password="strongpass123")
        response = self.client.post(
            "/api/registration/login/",
            {"username": "loginuser", "password": "strongpass123"},
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("token", response.data)

    def test_login_with_wrong_password_fails(self):
        User.objects.create_user(username="loginuser", password="strongpass123")
        response = self.client.post(
            "/api/registration/login/",
            {"username": "loginuser", "password": "wrong"},
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_logout_deletes_token(self):
        user = User.objects.create_user(username="logoutuser", password="strongpass123")
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION="Token " + token.key)

        response = self.client.post("/api/registration/logout/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(Token.objects.filter(user=user).exists())

    def test_standard_token_endpoint_works(self):
        User.objects.create_user(username="tokenuser", password="strongpass123")
        response = self.client.post(
            "/api/api-token-auth/",
            {"username": "tokenuser", "password": "strongpass123"},
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("token", response.data)

    def test_registration_and_login_pages_are_served(self):
        for url_name, template in (
            ("register-page", "register.html"),
            ("login-page", "login.html"),
        ):
            response = self.client.get(reverse(url_name))
            self.assertEqual(response.status_code, status.HTTP_200_OK)
            self.assertTemplateUsed(response, template)
