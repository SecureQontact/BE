import re
from dataclasses import dataclass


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

@dataclass(frozen=True)
class RejectionReason:
    value: str

    def __post_init__(self):
        # 1. not null
        if self.value is None:
            raise ValueError("Rejection reason is required")

        # 2. tipo
        if not isinstance(self.value, str):
            raise TypeError("Rejection reason must be a string")

        # 3. normalizzazione
        cleaned = self.value.strip()

        # 4. dimensione: 10-500 caratteri
        if len(cleaned) < 10 or len(cleaned) > 500:
            raise ValueError("Rejection reason must be between 10 and 500 characters")

        # 5. salvo il valore pulito
        object.__setattr__(self, "value", cleaned)

    def __str__(self) -> str:
        return self.value

@dataclass(frozen=True)
class AcademicEmail:
    value: str

    def __post_init__(self):
        # 1. not null
        if self.value is None:
            raise ValueError("Academic email is required")

        # 2. tipo
        if not isinstance(self.value, str):
            raise TypeError("Academic email must be a string")

        # 3. normalizzazione: spazi via, tutto minuscolo
        cleaned = self.value.strip().lower()

        # 4. dimensione: massimo 254 caratteri (limite standard delle email)
        if len(cleaned) > 254:
            raise ValueError("Academic email is too long")

        # 5. formato + dominio istituzionale
        if re.fullmatch(r'[a-z0-9._%+-]+@(unical\.it|studenti\.unical\.it)', cleaned) is None:
            raise ValueError("Academic email must belong to an institutional domain")

        # 6. salvo il valore pulito
        object.__setattr__(self, "value", cleaned)

    def __str__(self) -> str:
        return self.value