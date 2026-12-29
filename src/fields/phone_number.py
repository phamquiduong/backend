import re
from typing import Annotated

from pydantic import Field
from pydantic.functional_validators import AfterValidator, BeforeValidator
from pydantic_core import PydanticCustomError

PHONE_NUMBER_REGEX = r"^\+[1-9]\d{1,14}$"
DEFAULT_COUNTRY_CODE = "+84"


def normalize_phone_number(v: str) -> str:
    v = re.sub(r"[\s\-().]", "", v.strip())

    if v.startswith("+"):  # Keep international E.164 numbers as-is
        return v

    # Convert local Vietnamese format (e.g., 0912...) to default country code
    if v.startswith("0"):
        return DEFAULT_COUNTRY_CODE + v[1:]

    # Prepend default country code for bare local digits
    return DEFAULT_COUNTRY_CODE + v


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
        description=f"Phone number in international E.164 format (defaults to {DEFAULT_COUNTRY_CODE} for local numbers).",
        examples=["+84912345678", "+14155552671"],
        json_schema_extra={
            "format": "tel",
        },
    ),
    BeforeValidator(normalize_phone_number),
    AfterValidator(validate_phone_number),
]
