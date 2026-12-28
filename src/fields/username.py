import re
from typing import Annotated

from pydantic import Field
from pydantic.functional_validators import AfterValidator, BeforeValidator
from pydantic_core import PydanticCustomError

USERNAME_REGEX = r"^[a-z0-9_-]+$"


def normalize_username(v: str) -> str:
    return v.lower()


def validate_username(v: str) -> str:
    if not re.fullmatch(USERNAME_REGEX, v):
        raise PydanticCustomError("not_match_regex", "Username does not match the regex.", {"regex": USERNAME_REGEX})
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
    BeforeValidator(normalize_username),
    AfterValidator(validate_username),
]
