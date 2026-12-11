"""URL configuration for the Little Lemon project.

The site serves static HTML pages with Django templates and exposes the
REST API under /api/.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path("admin/", admin.site.urls),
    # ------------------------------------------------------------------
    # Static HTML pages served by Django templates
    # ------------------------------------------------------------------
    path("", TemplateView.as_view(template_name="index.html"), name="home"),
    path("menu/", TemplateView.as_view(template_name="menu.html"), name="menu-page"),
    path(
        "bookings/",
        TemplateView.as_view(template_name="bookings.html"),
        name="bookings-page",
    ),
    path("register/", TemplateView.as_view(template_name="register.html"), name="register-page"),
    path("login/", TemplateView.as_view(template_name="login.html"), name="login-page"),
    # ------------------------------------------------------------------
    # REST API
    # ------------------------------------------------------------------
    path("api/", include("menu.urls")),
    path("api/", include("bookings.urls")),
    path("api/registration/", include("registration.urls")),
    # Token endpoint for Insomnia / other REST clients
    path("api/api-token-auth/", obtain_auth_token, name="api-token-auth"),
    # Browsable API login/logout
    path("api/auth/", include("rest_framework.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
