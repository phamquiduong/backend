"""create users table

Revision ID: 23226ac145e2
Revises:
Create Date: 2026-12-27 22:42:01.801376

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "23226ac145e2"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.Uuid(), primary_key=True, server_default=sa.text("uuidv7()")),
        # Username
        sa.Column("username", sa.String(255), nullable=False, unique=True),
        sa.Column("password", sa.String(128)),
        # Email
        sa.Column("email", sa.String(255), unique=True),
        sa.Column("is_email_verified", sa.Boolean(), nullable=False, server_default=sa.false()),
        # Google ID
        sa.Column("google_id", sa.String(255), unique=True),
        # Phone number
        sa.Column("phone_number", sa.String(16), unique=True),
        sa.Column("is_phone_verified", sa.Boolean(), nullable=False, server_default=sa.false()),
        # Status and Permission
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        # Personal info
        sa.Column("first_name", sa.String(128)),
        sa.Column("middle_name", sa.String(128)),
        sa.Column("last_name", sa.String(128)),
        # Tracking
        sa.Column("last_password_change", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )


def downgrade() -> None:
    op.drop_table("users")
