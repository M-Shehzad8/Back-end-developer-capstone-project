from django.urls import path

from .views import LoginViewSet, LogoutView, RegistrationViewSet

app_name = "registration"

urlpatterns = [
    path(
        "",
        RegistrationViewSet.as_view({"post": "create"}),
        name="register",
    ),
    path(
        "login/",
        LoginViewSet.as_view({"post": "create"}),
        name="login",
    ),
    path(
        "logout/",
        LogoutView.as_view({"post": "create"}),
        name="logout",
    ),
]
