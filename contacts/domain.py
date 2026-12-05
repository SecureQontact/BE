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
class AcademicEmail:

    value:str

    def __post_init__(self):

        if self.value is None or self.value=="":
            raise ValueError("Accademic Email is required")

        if not isinstance(self.value, str):
            raise TypeError("Accademic Email must be a string")

        cleaned= self.value.strip().replace(' ','')

        # improve by equals to fiscal code lenght
        if len(cleaned)>264:
            raise ValueError("Accademic Email must not be longer than 264")

        # improve add validation fiscal code
        if re.fullmatch(r'[A-Za-z0-9._%+-]+@(studenti\.unical\.it|unical\.it)',cleaned) is None:
            raise ValueError("Academic Email is not valid")

        object.__setattr__(self,"value",cleaned)

    def __str__(self) -> str:
        return f'{self.value}'


@dataclass(frozen=True)
class MotivationText:
    value:str

    def __post_init__(self):

        if self.value is None or self.value=="":
            raise ValueError("Motivation Text is required")

        if not isinstance(self.value,str):
            raise TypeError("Invalide type of MovitavionText")

        cleaned=self.value.strip()

        if not 20 <= len(cleaned) <= 500:
            raise ValueError("Motivation Text must be between 20 and 500 characters")

        object.__setattr__(self,"value",cleaned)

    def __str__(self) -> str:

        return f'{self.value}'


@dataclass(frozen=True)
class RejectionReason:
    value: str

    def __post_init__(self):

        if self.value is None or self.value == "":
            raise ValueError("Rejection Reason is required")

        if not isinstance(self.value, str):
            raise TypeError("Rejection Reason must be a string")

        cleaned = self.value.strip()

        if not 10 <= len(cleaned) <= 500:
            raise ValueError("Rejection Reason must be between 10 and 500 characters")

        object.__setattr__(self, "value", cleaned)

    def __str__(self) -> str:
        return f'{self.value}'
