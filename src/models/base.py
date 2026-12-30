import uuid
from datetime import UTC, datetime
from uuid import UUID

from sqlmodel import Field, SQLModel


class UUIDPrimaryMixin(SQLModel):
    id: UUID = Field(default_factory=uuid.uuid7, primary_key=True)


class TimestampMixin(SQLModel):
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
