from django.test import TestCase
from django.contrib.auth.models import User
from menu.models import MenuItem
from bookings.models import Book
from registration.models import Registration


class MenuItemTest(TestCase):
    def test_create_menu_item(self):
        item = MenuItem.objects.create(name="Lemonade", price=3.50, description="Fresh")
        self.assertEqual(str(item), "Lemonade")


class BookTest(TestCase):
    def test_create_booking(self):
        user = User.objects.create_user(username="testuser", password="testpass")
        book = Book.objects.create(customer=user, table_number="T1", total_amount=50.00)
        self.assertEqual(str(book), "testuser - Table T1")


class RegistrationTest(TestCase):
    def test_create_registration(self):
        user = User.objects.create_user(username="reguser", password="regpass")
        reg = Registration.objects.create(user=user, email="reg@test.com")
        self.assertEqual(str(reg), "Registration for reguser")
