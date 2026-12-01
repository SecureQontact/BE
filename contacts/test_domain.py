import pytest

from contacts.domain import PhoneNumber, PersonName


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