from datetime import datetime, timezone as dt_timezone

from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from .models import Booking


class BookingModelTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="testpass123")

    def test_string_representation(self):
        booking = Booking.objects.create(
            customer=self.user,
            table_number=1,
            no_of_guests=2,
            booking_date=datetime(2026, 1, 1, 18, 0, tzinfo=dt_timezone.utc),
            total_amount="50.00",
        )
        self.assertEqual(str(booking), "testuser - Table 1 on 2026-01-01 18:00")

    def test_default_guest_count(self):
        booking = Booking.objects.create(
            customer=self.user,
            table_number=2,
            booking_date=timezone.now(),
        )
        self.assertEqual(booking.no_of_guests, 1)


class BookingAPITests(APITestCase):
    def setUp(self):
        Booking.objects.all().delete()
        self.user = User.objects.create_user(username="bookuser", password="testpass123")
        self.token = Token.objects.create(user=self.user)
        self.booking = Booking.objects.create(
            customer=self.user,
            table_number=5,
            no_of_guests=4,
            booking_date=datetime(2026, 6, 1, 19, 0, tzinfo=dt_timezone.utc),
            total_amount="75.00",
        )

    def authenticate(self):
        self.client.credentials(HTTP_AUTHORIZATION="Token " + self.token.key)

    def test_anyone_can_list_bookings(self):
        response = self.client.get("/api/bookings/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["customer"], "bookuser")

    def test_anonymous_user_cannot_create_booking(self):
        response = self.client.post(
            "/api/bookings/",
            {"table_number": 3, "no_of_guests": 2, "booking_date": "2026-07-01T18:00:00Z", "total_amount": "20.00"},
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authenticated_user_can_create_booking(self):
        self.authenticate()
        response = self.client.post(
            "/api/bookings/",
            {
                "table_number": 7,
                "no_of_guests": 3,
                "booking_date": "2026-07-01T18:00:00Z",
                "total_amount": "42.50",
            },
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        created = Booking.objects.get(table_number=7)
        self.assertEqual(created.customer, self.user)
        self.assertEqual(str(created.no_of_guests), "3")

    def test_customer_field_cannot_be_spoofed(self):
        other = User.objects.create_user(username="other", password="testpass123")
        self.authenticate()
        response = self.client.post(
            "/api/bookings/",
            {
                "customer": other.id,
                "table_number": 8,
                "no_of_guests": 2,
                "booking_date": "2026-07-02T18:00:00Z",
                "total_amount": "30.00",
            },
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.get(table_number=8).customer, self.user)

    def test_authenticated_user_can_update_booking(self):
        self.authenticate()
        response = self.client.patch(
            f"/api/bookings/{self.booking.id}/",
            {"no_of_guests": 6},
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.booking.refresh_from_db()
        self.assertEqual(self.booking.no_of_guests, 6)

    def test_authenticated_user_can_delete_booking(self):
        self.authenticate()
        response = self.client.delete(f"/api/bookings/{self.booking.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Booking.objects.filter(id=self.booking.id).exists())

    def test_zero_guests_is_rejected(self):
        self.authenticate()
        response = self.client.post(
            "/api/bookings/",
            {"table_number": 9, "no_of_guests": 0, "booking_date": "2026-07-03T18:00:00Z"},
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_bookings_page_is_served(self):
        response = self.client.get(reverse("bookings-page"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTemplateUsed(response, "bookings.html")
