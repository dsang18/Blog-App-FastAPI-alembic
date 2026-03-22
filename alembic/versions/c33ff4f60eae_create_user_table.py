"""create user table

Revision ID: c33ff4f60eae
Revises: e1ddb3ec20cc
Create Date: 2026-03-22 16:31:16.002483

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c33ff4f60eae'
down_revision: Union[str, Sequence[str], None] = 'e1ddb3ec20cc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('users',
                    sa.Column('id', sa.Integer(), nullable=False, autoincrement=True, primary_key=True),
                    sa.Column('email', sa.String(), nullable=False, unique=True),
                    sa.Column('password', sa.String(), nullable=False),
                    sa.Column('created_at', sa.TIMESTAMP(timezone=True),
                              server_default=sa.text('now()'), nullable=False),
                )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('users')
    pass
