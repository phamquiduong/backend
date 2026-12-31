import re
from typing import Annotated

from pydantic import Field
from pydantic.functional_validators import AfterValidator
from pydantic_core import PydanticCustomError

_PASSWORD_REGEX = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z0-9]).+$"


def _validate_password(v: str) -> str:
    if not re.fullmatch(_PASSWORD_REGEX, v):
        raise PydanticCustomError("not_match_regex", "Password does not match the regex.", {"regex": _PASSWORD_REGEX})
    return v


PasswordField = Annotated[
    str,
    Field(
        title="Password",
        description="Strong password (8-64 chars, include uppercase, lowercase, number and special character).",
        min_length=8,
        max_length=64,
        examples=["P@ssExample123!"],
        json_schema_extra={
            "format": "password",
            "writeOnly": True,
        },
    ),
    AfterValidator(_validate_password),
]
