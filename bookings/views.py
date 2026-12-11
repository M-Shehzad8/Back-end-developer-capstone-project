from rest_framework import permissions, viewsets

from .models import Booking
from .serializers import BookingSerializer


class BookViewSet(viewsets.ModelViewSet):
    """CRUD API for table bookings.

    Reading is public; creating, updating and deleting a booking requires a
    valid token/session. The customer is assigned automatically from the
    authenticated user, so clients never need to send a user id.
    """

    queryset = Booking.objects.select_related("customer").all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)
