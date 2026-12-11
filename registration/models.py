from django.conf import settings
from django.db import models


class Registration(models.Model):
    """Extra profile information stored alongside a Django ``User``.

    Passwords are intentionally *not* stored here: Django's auth system keeps
    them hashed in ``auth_user``.
    """

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="registration",
    )
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Registration for {self.user.username}"
