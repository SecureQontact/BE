from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models

from contacts.domain import PhoneNumber


def validate_private_phone(value):
    """Riusa il domain primitive PhoneNumber: il numero invalido non entra nel DB."""
    try:
        PhoneNumber(value)
    except (ValueError, TypeError) as exc:
        raise ValidationError(str(exc))


class UserProfile(models.Model):
    class Role(models.TextChoices):
        STUDENT = "STUDENT", "Student"
        PROFESSOR = "PROFESSOR", "Professor"
        ADMIN = "ADMIN", "Admin"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    role = models.CharField(max_length=10, choices=Role.choices)
    # Mai esposto nelle API: lo userà solo il proxy lato server
    private_phone = models.CharField(
        max_length=16,
        blank=True,
        default="",
        validators=[validate_private_phone],
    )

    def __str__(self) -> str:
        return f"{self.user.username} ({self.role})"