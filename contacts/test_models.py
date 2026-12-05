import pytest
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError

from contacts.models import UserProfile

User = get_user_model()

# Senza questo marker pytest-django blocca l'accesso al database
pytestmark = pytest.mark.django_db


def make_user(username="mario"):
    return User.objects.create_user(username=username, password="pw-di-test-123")


def test_profile_can_be_created_with_role():
    profile = UserProfile.objects.create(user=make_user(), role=UserProfile.Role.STUDENT)
    profile.full_clean()
    assert profile.role == "STUDENT"


def test_professor_can_have_private_phone():
    profile = UserProfile(user=make_user(), role=UserProfile.Role.PROFESSOR,
                          private_phone="3331234567")
    profile.full_clean()  # non deve sollevare errori


def test_private_phone_is_optional():
    profile = UserProfile(user=make_user(), role=UserProfile.Role.STUDENT)
    profile.full_clean()
    assert profile.private_phone == ""


def test_invalid_role_fails_validation():
    profile = UserProfile(user=make_user(), role="HACKER")
    with pytest.raises(ValidationError):
        profile.full_clean()


def test_invalid_private_phone_fails_validation():
    profile = UserProfile(user=make_user(), role=UserProfile.Role.PROFESSOR,
                          private_phone="abc")
    with pytest.raises(ValidationError):
        profile.full_clean()


def test_user_can_have_only_one_profile():
    user = make_user()
    UserProfile.objects.create(user=user, role=UserProfile.Role.STUDENT)
    with pytest.raises(IntegrityError):
        UserProfile.objects.create(user=user, role=UserProfile.Role.PROFESSOR)


def test_deleting_user_deletes_profile():
    user = make_user()
    UserProfile.objects.create(user=user, role=UserProfile.Role.STUDENT)
    user.delete()
    assert UserProfile.objects.count() == 0


def test_str_shows_username_and_role():
    profile = UserProfile.objects.create(user=make_user("anna"), role=UserProfile.Role.ADMIN)
    assert str(profile) == "anna (ADMIN)"