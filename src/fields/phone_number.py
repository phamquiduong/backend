import re
from typing import Annotated

from pydantic import Field
from pydantic.functional_validators import AfterValidator, BeforeValidator
from pydantic_core import PydanticCustomError

_PHONE_NUMBER_REGEX = r"^\+[1-9]\d{1,14}$"
_DEFAULT_COUNTRY_CODE = "+84"


def _normalize_phone_number(v: str) -> str:
    v = re.sub(r"[\s\-().]", "", v.strip())

    if v.startswith("+"):  # Keep international E.164 numbers as-is
        return v

    # Convert local Vietnamese format (e.g., 0912...) to default country code
    if v.startswith("0"):
        return _DEFAULT_COUNTRY_CODE + v[1:]

    # Prepend default country code for bare local digits
    return _DEFAULT_COUNTRY_CODE + v


def _validate_phone_number(v: str) -> str:
    if not re.fullmatch(_PHONE_NUMBER_REGEX, v):
        raise PydanticCustomError(
            "not_match_regex", "Phone number does not match the regex.", {"regex": _PHONE_NUMBER_REGEX}
        )
    return v


PhoneNumberField = Annotated[
    str,
    Field(
        title="Phone number",
        description=f"Phone number in international E.164 format (defaults to {_DEFAULT_COUNTRY_CODE} for local numbers).",
        examples=["+84912345678", "+14155552671"],
        json_schema_extra={
            "format": "tel",
        },
    ),
    BeforeValidator(_normalize_phone_number),
    AfterValidator(_validate_phone_number),
]
