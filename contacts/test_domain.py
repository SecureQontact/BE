import pytest

from contacts.domain import PhoneNumber, PersonName, AcademicEmail, MotivationText, RejectionReason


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



######################## ACCADEMIC EMAIL TEST ##########################

def test_print_academic_email():
    print(f'{AcademicEmail("gino@studenti.unical.it")}')

def test_value_of_academic_email_is_required():
    with pytest.raises(ValueError):
        AcademicEmail(None)

def test_invalide_persone_type_raise_typeerror():
    with pytest.raises(TypeError):
        AcademicEmail(123)

def test_invalide_leng_for_email():
    with pytest.raises(ValueError):
        email="a"*256+"@unical.it"
        print(email)
        AcademicEmail(email)

def test_invalide_academic_email_raise_valueerror():
    with pytest.raises(ValueError):
        AcademicEmail("pippo@pippo.it")


#############################  MotivationText ###########

def test_motivation_text_is_required():
    with pytest.raises(ValueError):
        MotivationText("")


def test_invalide_motivation_text_type_raise_typeerror():
    with pytest.raises(TypeError):
        MotivationText(123)

def test_motivation_text_must_be_between_20_50():
    with pytest.raises(ValueError):
        MotivationText("ciao come stai")

def test_print_movitation_text():
    print()

def test_valid_motivation_text_is_stripped():
    assert MotivationText("  Ho bisogno di aiuto per la tesi urgentemente  ").value == "Ho bisogno di aiuto per la tesi urgentemente"

def test_motivation_text_str():
    assert str(MotivationText("Richiesta di chiarimenti pre-esame")) == "Richiesta di chiarimenti pre-esame"

######################## REJECTION REASON TEST ##########################

def test_valid_rejection_reason_is_stripped():
    assert RejectionReason("  Non sono disponibile in questo periodo  ").value == "Non sono disponibile in questo periodo"

def test_rejection_reason_required():
    with pytest.raises(ValueError):
        RejectionReason(None)

def test_rejection_reason_empty_raises_value_error():
    with pytest.raises(ValueError):
        RejectionReason("")

def test_rejection_reason_type_raises_type_error():
    with pytest.raises(TypeError):
        RejectionReason(123)

def test_rejection_reason_too_short_raises_value_error():
    with pytest.raises(ValueError):
        RejectionReason("breve")          # 5 < 10

def test_rejection_reason_too_long_raises_value_error():
    with pytest.raises(ValueError):
        RejectionReason("a" * 501)

def test_rejection_reason_str():
    assert str(RejectionReason("Non disponibile ora")) == "Non disponibile ora"
