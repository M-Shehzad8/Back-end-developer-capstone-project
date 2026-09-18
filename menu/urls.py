from django.urls import path
from . import views

app_name = 'menu'

urlpatterns = [
    path('menu-items/', views.MenuItemViewSet.as_view({'get': 'list', 'post': 'create'}), name='menu-items'),
    path('menu-items/<int:pk>/', views.MenuItemViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='menu-item-detail'),
]