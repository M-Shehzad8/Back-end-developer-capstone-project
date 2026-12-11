from django.conf import settings
from django.db import models


class Booking(models.Model):
    """A table booking made by a registered customer."""

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bookings",
    )
    table_number = models.PositiveIntegerField()
    no_of_guests = models.PositiveIntegerField(default=1)
    booking_date = models.DateTimeField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-booking_date", "-id"]

    def __str__(self):
        return (
            f"{self.customer.username} - Table {self.table_number} "
            f"on {self.booking_date:%Y-%m-%d %H:%M}"
        )
