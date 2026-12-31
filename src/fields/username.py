import re
from typing import Annotated

from pydantic import Field
from pydantic.functional_validators import AfterValidator, BeforeValidator
from pydantic_core import PydanticCustomError

_USERNAME_REGEX = r"^[a-z0-9_-]+$"


def _normalize_username(v: str) -> str:
    return v.lower()


def _validate_username(v: str) -> str:
    if not re.fullmatch(_USERNAME_REGEX, v):
        raise PydanticCustomError("not_match_regex", "Username does not match the regex.", {"regex": _USERNAME_REGEX})
    return v


UsernameField = Annotated[
    str,
    Field(
        title="Username",
        description="Username (4-255 characters, lowercase letters, numbers, underscores and hyphens).",
        min_length=4,
        max_length=255,
        examples=["user_example"],
    ),
    BeforeValidator(_normalize_username),
    AfterValidator(_validate_username),
]
