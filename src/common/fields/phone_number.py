import re
from typing import Annotated

from pydantic import Field
from pydantic.functional_validators import AfterValidator, BeforeValidator
from pydantic_core import PydanticCustomError

PHONE_NUMBER_REGEX = r"^\+[1-9]\d{1,14}$"


def normalize_phone_number(v: str) -> str:
    v = v.strip()

    if v.startswith("0"):
        return "+84" + v[1:]

    if v.startswith("+84"):
        return v

    return "+84" + v


def validate_phone_number(v: str) -> str:
    if not re.fullmatch(PHONE_NUMBER_REGEX, v):
        raise PydanticCustomError(
            "not_match_regex", "Phone number does not match the regex.", {"regex": PHONE_NUMBER_REGEX}
        )
    return v


PhoneNumberField = Annotated[
    str,
    Field(
        title="Phone number",
        description="Vietnamese phone number in international format (+84).",
        examples=["+84912345678"],
        json_schema_extra={
            "format": "tel",
        },
    ),
    BeforeValidator(normalize_phone_number),
    AfterValidator(validate_phone_number),
]
