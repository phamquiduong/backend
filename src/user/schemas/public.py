from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from common.fields import EmailField, GoogleIDField, PhoneNumberField, UsernameField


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
    first_name: str | None
    middle_name: str | None
    last_name: str | None

    # Tracking
    last_password_change: datetime
    created_at: datetime
    updated_at: datetime
