"""add content column to post table

Revision ID: e1ddb3ec20cc
Revises: 09efd3b85ee0
Create Date: 2026-03-22 16:25:55.574666

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e1ddb3ec20cc'
down_revision: Union[str, Sequence[str], None] = '09efd3b85ee0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
