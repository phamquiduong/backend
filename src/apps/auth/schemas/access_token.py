import uuid
from datetime import UTC, datetime

from pydantic import BaseModel, Field

from apps.auth.consts.token_type import TokenType
from config import ACCESS_EXP
from models.user import User


class AccessTokenPayload(BaseModel):
    sub: uuid.UUID

    type: TokenType = TokenType.ACCESS

    iat: datetime = Field(default_factory=lambda: datetime.now(UTC))
    exp: datetime = Field(default_factory=lambda: datetime.now(UTC) + ACCESS_EXP)

    @classmethod
    def from_user(cls, user: User):
        return cls(sub=user.id)
