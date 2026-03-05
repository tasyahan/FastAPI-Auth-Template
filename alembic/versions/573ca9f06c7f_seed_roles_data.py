"""seed roles data

Revision ID: 573ca9f06c7f
Revises: 1261ec7610dc
Create Date: 2026-03-05 11:06:04.037983

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '573ca9f06c7f'
down_revision: Union[str, Sequence[str], None] = '1261ec7610dc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    roles_table = sa.table(
        "roles",
        sa.column("name", sa.String),
        sa.column("type", sa.String),
    )

    op.bulk_insert(
        roles_table,
        [
            {"name": "Super Admin", "type": "5uper_4dmin"},
            {"name": "Admin", "type": "4dmin"},
            {"name": "Staff", "type": "5t4ff"},
            {"name": "User", "type": "u5er"},
        ],
    )


def downgrade():
    op.execute("DELETE FROM roles")
