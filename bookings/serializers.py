from rest_framework import serializers

from .models import Booking


class BookingSerializer(serializers.ModelSerializer):
    # The customer is taken from the authenticated request, so it is read-only
    # for API clients and exposed as a username.
    customer = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Booking
        fields = [
            "id",
            "customer",
            "table_number",
            "no_of_guests",
            "booking_date",
            "total_amount",
            "created_at",
        ]

    def validate_no_of_guests(self, value):
        if value < 1:
            raise serializers.ValidationError("There must be at least one guest.")
        return value
