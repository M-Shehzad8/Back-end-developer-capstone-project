"""
URL configuration for littlelemon project.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('menu.urls')),
    path('api/', include('bookings.urls')),
    path('api/registration/', include('registration.urls')),
    path('api/auth/', include('rest_framework.urls')),
    path('api/api-token-auth/', include('rest_framework.urls')),
    path('', RedirectView.as_view(url='/api/menu-items/', permanent=False)),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)