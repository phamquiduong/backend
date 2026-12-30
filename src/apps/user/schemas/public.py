from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field

from fields.email import EmailField
from fields.google_id import GoogleIDField
from fields.phone_number import PhoneNumberField
from fields.username import UsernameField
from models.user import User


class UserPublic(BaseModel):
    id: UUID

    # Username
    username: UsernameField

    # Email
    email: EmailField | None
    is_email_verified: bool

    # Google ID
    google_id: GoogleIDField | None

    # Phone number
    phone_number: PhoneNumberField | None
    is_phone_verified: bool

    # Status and Permission
    is_active: bool

    # Personal info
    first_name: str | None = Field(examples=["A"])
    middle_name: str | None = Field(examples=["Van"])
    last_name: str | None = Field(examples=["Nguyen"])

    # Tracking
    last_password_change: datetime
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_model(cls, user: User):
        return cls.model_validate(user.model_dump())
