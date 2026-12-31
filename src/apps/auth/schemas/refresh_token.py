import uuid
from datetime import UTC, datetime

from pydantic import BaseModel, Field

from apps.auth.consts.token_type import TokenType
from config import REFRESH_EXP
from models.user import User


class RefreshTokenPayload(BaseModel):
    sub: uuid.UUID
    version: uuid.UUID

    jti: uuid.UUID = Field(default_factory=uuid.uuid4)

    type: TokenType = TokenType.REFRESH

    iat: datetime = Field(default_factory=lambda: datetime.now(UTC))
    exp: datetime = Field(default_factory=lambda: datetime.now(UTC) + REFRESH_EXP)

    @classmethod
    def from_user(cls, user: User):
        return cls(sub=user.id, version=user.version)
