import pytest
from django.contrib.auth import get_user_model
from django.utils import timezone

from contacts.models import ContactPermission, UserProfile


################################### USER PROFILE #######################################

def test_print_user_profile():
    user=get_user_model()
    u = user(username="mario")
    profile=UserProfile(user=u,private_phone="096220012")
    print(f'PROFILE : {profile}')





################################### CONTANCT PERMISSION ################################

def test_contact_permission_becomes_approved():
    contant_permission=ContactPermission(state=ContactPermission.State.PENDING)
    contant_permission.approve(24)
    assert contant_permission.state == ContactPermission.State.APPROVED

def test_contact_permission_invalide_hours_raise_typeerror():
    with pytest.raises(TypeError):
        ContactPermission(state=ContactPermission.State.PENDING).approve("ciao")

def test_contact_permission_negative_hours_raise_valueerror():
    with pytest.raises(ValueError):
        ContactPermission(state=ContactPermission.State.PENDING).approve(0)

def test_contact_permission_no_peding_state_cant_be_approved():
    with pytest.raises(ValueError):
        ContactPermission(state=ContactPermission.State.EXPIRED).approve(24)


def test_contact_permission_must_be_approved_to_be_revoke():
    with pytest.raises(ValueError):
        ContactPermission(state=ContactPermission.State.PENDING).revoke()

def test_contact_permission_becomes_revoke():
    c_p=ContactPermission(state=ContactPermission.State.PENDING)
    c_p.approve(24)
    c_p.revoke()

def test_contact_permission_becomes_rejected():
    reason = "Please use the official student support channel for this type of question."
    c_p = ContactPermission()
    c_p.reject(reason)
    assert c_p.state == ContactPermission.State.REJECTED
    assert c_p.rejection_reason == reason

def test_contact_permission_must_be_pending_to_be_reject():
    with pytest.raises(ValueError):
        c_p=ContactPermission(state=ContactPermission.State.APPROVED)
        c_p.reject("Please use the official student support channel for this type of question.")

def test_contant_permission_must_have_valide_reason_type_to_be_rejected():
    with pytest.raises(ValueError):
        c_p=ContactPermission()
        c_p.reject("")

def test_contact_permission_is_active():
    c_p= ContactPermission()
    c_p.approve(24)
    assert c_p.is_active() == True

def test_contact_permission_with_state_pending_return_is_active_false():
    c_p = ContactPermission(state=ContactPermission.State.PENDING)
    assert c_p.is_active() == False