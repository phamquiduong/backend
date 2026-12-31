"""add column version to users table

Revision ID: 0203d67c24af
Revises: 23226ac145e2
Create Date: 2026-12-31 10:10:16.495672

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "0203d67c24af"
down_revision: str | Sequence[str] | None = "23226ac145e2"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "users",
        sa.Column("version", sa.Uuid(), server_default=sa.text("uuidv4()")),
    )


def downgrade() -> None:
    op.drop_column("users", "version")
