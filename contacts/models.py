from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from contacts.domain import MotivationText, PhoneNumber, RejectionReason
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


class ContactPermission(models.Model):
    class State(models.TextChoices):
        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"
        REVOKED = "REVOKED", "Revoked"
        EXPIRED = "EXPIRED", "Expired"

    student = models.ForeignKey(
        UserProfile, on_delete=models.CASCADE, related_name="requests_sent"
    )
    professor = models.ForeignKey(
        UserProfile, on_delete=models.CASCADE, related_name="requests_received"
    )
    motivation = models.TextField()
    state = models.CharField(
        max_length=10, choices=State.choices, default=State.PENDING
    )
    expires_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    rejection_reason = models.TextField(blank=True, default="")

    def __str__(self) -> str:
        return f"{self.student} -> {self.professor} [{self.state}]"

    # ---------- validazione ----------
    def clean(self):
        if self.student_id and self.student.role != UserProfile.Role.STUDENT:
            raise ValidationError({"student": "Must have the STUDENT role"})
        if self.professor_id and self.professor.role != UserProfile.Role.PROFESSOR:
            raise ValidationError({"professor": "Must have the PROFESSOR role"})
        try:
            MotivationText(self.motivation)
        except (ValueError, TypeError) as exc:
            raise ValidationError({"motivation": str(exc)})

    # ---------- transizioni di stato ----------
    def _require_state(self, expected):
        if self.state != expected:
            raise ValueError(f"Illegal transition from {self.state}")

    def approve(self, expires_at):
        self._require_state(self.State.PENDING)
        if expires_at <= timezone.now():
            raise ValueError("Expiry must be in the future")
        self.state = self.State.APPROVED
        self.expires_at = expires_at
        self.save()

    def reject(self, reason):
        self._require_state(self.State.PENDING)
        # RejectionReason valida: not null, tipo, lunghezza 10-500
        self.rejection_reason = RejectionReason(reason).value
        self.state = self.State.REJECTED
        self.save()

    def revoke(self):
        self._require_state(self.State.APPROVED)
        self.state = self.State.REVOKED
        self.save()

    def expire(self):
        self._require_state(self.State.APPROVED)
        if self.expires_at > timezone.now():
            raise ValueError("Permission is not expired yet")
        self.state = self.State.EXPIRED
        self.save()

    def is_active(self) -> bool:
        return (
                self.state == self.State.APPROVED
                and self.expires_at is not None
                and self.expires_at > timezone.now()
        )