from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from .models import MenuItem


class MenuItemModelTests(APITestCase):
    def setUp(self):
        MenuItem.objects.all().delete()

    def test_string_representation(self):
        item = MenuItem.objects.create(
            name="Lemonade", price="3.50", description="Fresh", category="Drinks"
        )
        self.assertEqual(str(item), "Lemonade")
        self.assertEqual(item.category, "Drinks")


class MenuItemAPITests(APITestCase):
    def setUp(self):
        MenuItem.objects.all().delete()
        self.user = User.objects.create_user(username="menuuser", password="testpass123")
        self.token = Token.objects.create(user=self.user)
        self.item = MenuItem.objects.create(
            name="Greek Salad", price="12.50", description="With feta", category="Starters"
        )

    def authenticate(self):
        self.client.credentials(HTTP_AUTHORIZATION="Token " + self.token.key)

    def test_anyone_can_list_menu_items(self):
        response = self.client.get("/api/menu-items/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["name"], "Greek Salad")

    def test_anyone_can_retrieve_a_single_item(self):
        response = self.client.get(f"/api/menu-items/{self.item.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["price"], "12.50")

    def test_anonymous_user_cannot_create_item(self):
        response = self.client.post("/api/menu-items/", {"name": "Pizza", "price": "9.00"})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authenticated_user_can_create_item(self):
        self.authenticate()
        response = self.client.post(
            "/api/menu-items/",
            {"name": "Bruschetta", "price": "7.25", "description": "Tomato and basil", "category": "Starters"},
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(MenuItem.objects.filter(name="Bruschetta").exists())

    def test_authenticated_user_can_update_item(self):
        self.authenticate()
        response = self.client.put(
            f"/api/menu-items/{self.item.id}/",
            {"name": "Large Greek Salad", "price": "14.00", "description": "", "category": "Starters"},
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.item.refresh_from_db()
        self.assertEqual(self.item.name, "Large Greek Salad")

    def test_authenticated_user_can_delete_item(self):
        self.authenticate()
        response = self.client.delete(f"/api/menu-items/{self.item.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(MenuItem.objects.filter(id=self.item.id).exists())

    def test_negative_price_is_rejected(self):
        self.authenticate()
        response = self.client.post("/api/menu-items/", {"name": "Bad", "price": "-1.00"})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_menu_page_is_served(self):
        response = self.client.get(reverse("menu-page"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTemplateUsed(response, "menu.html")
