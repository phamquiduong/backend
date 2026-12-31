import uuid
from datetime import UTC, datetime

from sqlmodel import Field

from models.base import TimestampMixin, UUIDPrimaryMixin


class User(UUIDPrimaryMixin, TimestampMixin, table=True):
    # Username
    username: str = Field(max_length=255, unique=True)
    password: str | None = Field(max_length=128, default=None)

    # Email
    email: str | None = Field(max_length=255, unique=True, default=None)
    is_email_verified: bool = Field(default=False)

    # Google ID
    google_id: str | None = Field(max_length=255, unique=True, default=None)

    # Phone number
    phone_number: str | None = Field(max_length=16, unique=True, default=None)
    is_phone_verified: bool = Field(default=False)

    # Status and Permission
    is_active: bool = Field(default=True)

    # Personal info
    first_name: str | None = Field(max_length=128, default=None)
    middle_name: str | None = Field(max_length=128, default=None)
    last_name: str | None = Field(max_length=128, default=None)

    # Tracking
    last_password_change: datetime = Field(default_factory=lambda: datetime.now(UTC))

    # Version
    version: uuid.UUID = Field(default_factory=uuid.uuid4)

    # Metadata
    __tablename__: str = "users"
