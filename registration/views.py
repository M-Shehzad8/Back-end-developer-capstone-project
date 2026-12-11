from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework import permissions, status, viewsets
from rest_framework.authtoken.models import Token
from rest_framework.response import Response

from .models import Registration
from .serializers import LoginSerializer, RegistrationSerializer


class RegistrationViewSet(viewsets.GenericViewSet):
    """Register a new user and return an API token they can use immediately."""

    queryset = Registration.objects.select_related("user").all()
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        registration = serializer.save()
        token, _ = Token.objects.get_or_create(user=registration.user)
        return Response(
            {
                "message": "User registered successfully.",
                "user": {
                    "id": registration.user.id,
                    "username": registration.user.username,
                    "email": registration.email,
                },
                "token": token.key,
            },
            status=status.HTTP_201_CREATED,
        )


class LoginViewSet(viewsets.GenericViewSet):
    """Exchange a username and password for an API token."""

    serializer_class = LoginSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = authenticate(
            username=serializer.validated_data["username"],
            password=serializer.validated_data["password"],
        )
        if user is None:
            return Response(
                {"detail": "Invalid username or password."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        token, _ = Token.objects.get_or_create(user=user)
        return Response(
            {
                "message": "Login successful.",
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                },
                "token": token.key,
            }
        )


class LogoutView(viewsets.GenericViewSet):
    """Delete the token that was used for this request."""

    permission_classes = [permissions.IsAuthenticated]

    def create(self, request, *args, **kwargs):
        request.user.auth_token.delete()
        return Response({"message": "Logout successful."})
