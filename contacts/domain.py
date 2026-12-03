from contacts.domain import PhoneNumber, PersonName, MotivationText, RejectionReason

#dataclass leave boilerplate -> init - eq  (like record in java)
@dataclass(frozen=True)
class PhoneNumber:
    value:str

# special method called by python  (from dataclass) as last method of init(so validate here is good)
    def __post_init__(self):

        #not null
        if self.value is None:
            raise ValueError("Phone is required")

        #type of
        if not isinstance(self.value, str):
            raise TypeError("Phone number must be a string")

        #normalize
        cleaned=self.value.strip().replace(' ','')

        #lenght/dimension
        if len(cleaned)>16 or len(cleaned)<7:
            raise ValueError("Phone number must be between 15 and 7 digits")

        #format(regex-range-allowed value )
        if re.fullmatch(r'\+?\d{7,15}',cleaned) is None:
            raise ValueError("Phone number is not valid")

        # if is evrything ok set value
        object.__setattr__(self,"value",cleaned)

#toString
    def __str__(self) -> str:
        return f'{self.value}'

@dataclass(frozen=True)
class PersonName:

    value:str

    def __post_init__(self):
        #not null
        if self.value is None:
            raise ValueError("Persone Name is required")

        #type check
        if not isinstance(self.value, str):
            raise TypeError("Persone Name must be a string")

        #sanitize
        cleaned= self.value.strip()

        #lenght
        if len(cleaned)>20:
            raise ValueError("Persone Name must not be longer than 20")

        #type
        if re.fullmatch(r'[A-Za-z]+( [A-Za-z]+)*',cleaned) is None:
            raise ValueError("Persone Name is not valid")

        object.__setattr__(self,"value",cleaned)

    def __str__(self) -> str:
        return f'{self.value}'


@dataclass(frozen=True)
class MotivationText:
    value: str

    def __post_init__(self):
        # 1. not null
        if self.value is None:
            raise ValueError("Motivation is required")

        # 2. tipo
        if not isinstance(self.value, str):
            raise TypeError("Motivation must be a string")

        # 3. normalizzazione: via gli spazi ai bordi
        cleaned = self.value.strip()

        # 4. dimensione: 20-500 caratteri
        if len(cleaned) < 20 or len(cleaned) > 500:
            raise ValueError("Motivation must be between 20 and 500 characters")

        # 5. salvo il valore pulito (aggira il frozen, solo qui nell'init)
        object.__setattr__(self, "value", cleaned)

    def __str__(self) -> str:
        return self.value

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