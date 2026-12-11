from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import MenuItemViewSet

router = DefaultRouter()
router.register("menu-items", MenuItemViewSet, basename="menu-items")

app_name = "menu"

urlpatterns = [
    path("", include(router.urls)),
]
