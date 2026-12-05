import pytest
from datetime import timedelta
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.utils import timezone

from contacts.models import UserProfile, ContactPermission

User = get_user_model()
pytestmark = pytest.mark.django_db

MOTIVATION = "Devo parlare con lei per un esame urgente"
REASON = "Non disponibile in questo periodo"


def make_profile(username, role):
    user = User.objects.create_user(username=username, password="pw-di-test-123")
    return UserProfile.objects.create(user=user, role=role)


def make_permission(**kwargs):
    data = dict(
        student=make_profile("studente", UserProfile.Role.STUDENT),
        professor=make_profile("prof", UserProfile.Role.PROFESSOR),
        motivation=MOTIVATION,
    )
    data.update(kwargs)
    return ContactPermission.objects.create(**data)


def future():
    return timezone.now() + timedelta(hours=24)


def past():
    return timezone.now() - timedelta(hours=1)


# ---------- stato iniziale e validazione ----------

def test_new_permission_is_pending():
    perm = make_permission()
    assert perm.state == ContactPermission.State.PENDING
    assert perm.expires_at is None


def test_valid_permission_passes_full_clean():
    make_permission().full_clean()


def test_student_must_have_student_role():
    perm = make_permission(student=make_profile("x", UserProfile.Role.PROFESSOR))
    with pytest.raises(ValidationError):
        perm.full_clean()


def test_professor_must_have_professor_role():
    perm = make_permission(professor=make_profile("y", UserProfile.Role.STUDENT))
    with pytest.raises(ValidationError):
        perm.full_clean()


def test_short_motivation_fails_validation():
    perm = make_permission(motivation="troppo corta")
    with pytest.raises(ValidationError):
        perm.full_clean()


def test_str_shows_state():
    assert "PENDING" in str(make_permission())


# ---------- approve ----------

def test_approve_sets_state_and_expiry():
    perm = make_permission()
    exp = future()
    perm.approve(exp)
    assert perm.state == ContactPermission.State.APPROVED
    assert perm.expires_at == exp


def test_approve_with_past_expiry_raises():
    with pytest.raises(ValueError):
        make_permission().approve(past())


def test_approve_twice_raises():
    perm = make_permission()
    perm.approve(future())
    with pytest.raises(ValueError):
        perm.approve(future())


def test_approve_rejected_raises():
    perm = make_permission()
    perm.reject(REASON)
    with pytest.raises(ValueError):
        perm.approve(future())


# ---------- reject ----------

def test_reject_sets_state_and_reason():
    perm = make_permission()
    perm.reject(REASON)
    assert perm.state == ContactPermission.State.REJECTED
    assert perm.rejection_reason == REASON


def test_reject_without_reason_raises():
    with pytest.raises(ValueError):
        make_permission().reject(None)


def test_reject_with_short_reason_raises():
    with pytest.raises(ValueError):
        make_permission().reject("no")


def test_reject_approved_raises():
    perm = make_permission()
    perm.approve(future())
    with pytest.raises(ValueError):
        perm.reject(REASON)


# ---------- revoke ----------

def test_revoke_approved_permission():
    perm = make_permission()
    perm.approve(future())
    perm.revoke()
    assert perm.state == ContactPermission.State.REVOKED


def test_revoke_pending_raises():
    with pytest.raises(ValueError):
        make_permission().revoke()


def test_revoke_twice_raises():
    perm = make_permission()
    perm.approve(future())
    perm.revoke()
    with pytest.raises(ValueError):
        perm.revoke()


# ---------- is_active / expire ----------

def test_is_active_when_approved_and_not_expired():
    perm = make_permission()
    perm.approve(future())
    assert perm.is_active() is True


def test_is_not_active_when_pending():
    assert make_permission().is_active() is False


def test_is_not_active_when_revoked():
    perm = make_permission()
    perm.approve(future())
    perm.revoke()
    assert perm.is_active() is False


def test_is_not_active_when_expired_by_time():
    perm = make_permission()
    perm.approve(future())
    perm.expires_at = past()
    assert perm.is_active() is False


def test_expire_moves_overdue_approved_to_expired():
    perm = make_permission()
    perm.approve(future())
    perm.expires_at = past()
    perm.expire()
    assert perm.state == ContactPermission.State.EXPIRED


def test_expire_before_deadline_raises():
    perm = make_permission()
    perm.approve(future())
    with pytest.raises(ValueError):
        perm.expire()


def test_expire_pending_raises():
    with pytest.raises(ValueError):
        make_permission().expire()