import pytest
from dataclasses import FrozenInstanceError

from contacts.domain import PhoneNumber, PersonName, MotivationText, RejectionReason, AcademicEmail

######################## PHONE_NUMBER TEST ##########################

#Happy path (success)
def test_valide_phone_is_normalized():
    assert PhoneNumber("320 82 50 333").value==("3208250333")

#Test fail
def test_invalide_phone_type_raises_typeerror():
    with pytest.raises(TypeError):
        PhoneNumber(123)


#Test fail Phone requeire
def test_phone_is_required():
    with pytest.raises(ValueError):
        PhoneNumber(None)

def test_phone_must_be_between_7_16():
    with pytest.raises(ValueError):
        PhoneNumber("123545")

def test_phone_must_have_valid_input():
    with pytest.raises(ValueError):
        PhoneNumber("*35645645")

def test_phone_print_value():
    print(f'PHONE VALUE : {PhoneNumber("3331234567")}')

############################################################################



######################## PERSON_NAME TEST ##########################

def test_invalide_name_raises_value_error():
    with pytest.raises(ValueError):
        PersonName("5ds4e")

def test_print_person_name():
    print(f'{PersonName("Mario")}')

def test_valid_persone_name():
    assert PersonName("  Mario Michele ").value==("Mario Michele")

def test_persone_name_loger_than_20_raise_value_error():
    with pytest.raises(ValueError):
        PersonName("Mario Michele Santiago della vegas")

def test_invalide_persone_name_raise_typeerror():
    with pytest.raises(TypeError):
        PersonName(122)

def test_value_of_persone_name_is_required():
    with pytest.raises(ValueError):
        PersonName(None)

############################################################################



######################## MOTIVATION_TEXT TEST ##########################

# Happy path: i due estremi validi
def test_motivation_text_min_length_is_valid():
    assert MotivationText("a" * 20).value == "a" * 20

def test_motivation_text_max_length_is_valid():
    assert MotivationText("a" * 500).value == "a" * 500

# Normalizzazione: gli spazi ai bordi si tolgono
def test_motivation_text_is_stripped():
    assert MotivationText("  " + "a" * 20 + "  ").value == "a" * 20

# Dimensione: appena fuori dai limiti
def test_motivation_text_too_short_raises_value_error():
    with pytest.raises(ValueError):
        MotivationText("a" * 19)

def test_motivation_text_too_long_raises_value_error():
    with pytest.raises(ValueError):
        MotivationText("a" * 501)

# Gli spazi ai bordi non contano nella lunghezza
def test_motivation_text_spaces_do_not_count():
    with pytest.raises(ValueError):
        MotivationText("   " + "a" * 19 + "   ")

# Obbligatorio e tipo
def test_motivation_text_is_required():
    with pytest.raises(ValueError):
        MotivationText(None)

def test_motivation_text_wrong_type_raises_type_error():
    with pytest.raises(TypeError):
        MotivationText(123)

# Immutabilità
def test_motivation_text_is_immutable():
    text = MotivationText("a" * 20)
    with pytest.raises(FrozenInstanceError):
        text.value = "b" * 20

def test_motivation_text_str_returns_value():
    assert str(MotivationText("a" * 20)) == "a" * 20

############################################################################



######################## REJECTION_REASON TEST ##########################

def test_rejection_reason_min_length_is_valid():
    assert RejectionReason("a" * 10).value == "a" * 10

def test_rejection_reason_max_length_is_valid():
    assert RejectionReason("a" * 500).value == "a" * 500

def test_rejection_reason_is_stripped():
    assert RejectionReason("  " + "a" * 10 + "  ").value == "a" * 10

def test_rejection_reason_too_short_raises_value_error():
    with pytest.raises(ValueError):
        RejectionReason("a" * 9)

def test_rejection_reason_too_long_raises_value_error():
    with pytest.raises(ValueError):
        RejectionReason("a" * 501)

def test_rejection_reason_spaces_do_not_count():
    with pytest.raises(ValueError):
        RejectionReason("   " + "a" * 9 + "   ")

def test_rejection_reason_is_required():
    with pytest.raises(ValueError):
        RejectionReason(None)

def test_rejection_reason_wrong_type_raises_type_error():
    with pytest.raises(TypeError):
        RejectionReason(123)

def test_rejection_reason_is_immutable():
    reason = RejectionReason("a" * 10)
    with pytest.raises(FrozenInstanceError):
        reason.value = "b" * 10

def test_rejection_reason_str_returns_value():
    assert str(RejectionReason("a" * 10)) == "a" * 10

######################## ACADEMIC_EMAIL TEST ##########################

@pytest.mark.parametrize("email", ["mario.rossi@unical.it", "m.rossi@studenti.unical.it"])
def test_academic_email_valid_domains(email):
    assert AcademicEmail(email).value == email

def test_academic_email_is_normalized():
    assert AcademicEmail("  Mario.Rossi@UNICAL.it ").value == "mario.rossi@unical.it"

def test_academic_email_is_required():
    with pytest.raises(ValueError):
        AcademicEmail(None)

def test_academic_email_wrong_type_raises_type_error():
    with pytest.raises(TypeError):
        AcademicEmail(123)

def test_academic_email_too_long_raises_value_error():
    with pytest.raises(ValueError):
        AcademicEmail("a" * 250 + "@unical.it")

@pytest.mark.parametrize("email", [
    "mario@gmail.com",           # dominio non istituzionale
    "mario@unical.it.evil.com",  # inizia come quello giusto
    "mario@evilunical.it",       # finisce come quello giusto
    "mario@sub.unical.it",       # sottodominio non previsto
    "@unical.it",                # manca la parte locale
    "mario.unical.it",           # manca la chiocciola
])
def test_academic_email_invalid_raises_value_error(email):
    with pytest.raises(ValueError):
        AcademicEmail(email)

def test_academic_email_is_immutable():
    email = AcademicEmail("mario@unical.it")
    with pytest.raises(FrozenInstanceError):
        email.value = "altro@unical.it"

def test_academic_email_str_returns_value():
    assert str(AcademicEmail("mario@unical.it")) == "mario@unical.it"

######################## PHONE_NUMBER BOUNDARY ##########################

def test_phone_min_length_7_is_valid():
    assert PhoneNumber("1234567").value == "1234567"

def test_phone_max_length_15_is_valid():
    assert PhoneNumber("1" * 15).value == "1" * 15

def test_phone_with_plus_and_15_digits_is_valid():
    assert PhoneNumber("+" + "1" * 15).value == "+" + "1" * 15

def test_phone_16_digits_raises_value_error():
    with pytest.raises(ValueError):
        PhoneNumber("1" * 16)
