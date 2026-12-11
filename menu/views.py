from rest_framework import permissions, viewsets

from .models import MenuItem
from .serializers import MenuItemSerializer


class MenuItemViewSet(viewsets.ModelViewSet):
    """Full CRUD for the Little Lemon menu.

    Anyone can read the menu; creating, editing and deleting requires a
    registered (authenticated) user.
    """

    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
