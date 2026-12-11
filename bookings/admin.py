from django.contrib import admin

from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer",
        "table_number",
        "no_of_guests",
        "booking_date",
        "total_amount",
    )
    list_filter = ("booking_date",)
    search_fields = ("customer__username",)
    date_hierarchy = "booking_date"
