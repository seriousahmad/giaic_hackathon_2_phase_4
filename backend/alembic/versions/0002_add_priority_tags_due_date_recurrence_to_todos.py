"""Add priority, tags, due_date, and recurrence_pattern to todos table

Revision ID: 0002
Revises: 0001
Create Date: 2026-01-26 08:00:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes
import uuid


# revision identifiers, used by Alembic.
revision: str = '0002'
down_revision: Union[str, None] = '0001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Add new columns to todos table
    op.add_column('todos', sa.Column('priority', sa.VARCHAR(length=20), nullable=False, server_default='Medium'))
    op.add_column('todos', sa.Column('tags', sa.TEXT(), nullable=False, server_default='[]'))
    op.add_column('todos', sa.Column('due_date', sa.DateTime(), nullable=True))
    op.add_column('todos', sa.Column('recurrence_pattern', sa.VARCHAR(length=20), nullable=True))


def downgrade() -> None:
    # Remove the columns we added
    op.drop_column('todos', 'recurrence_pattern')
    op.drop_column('todos', 'due_date')
    op.drop_column('todos', 'tags')
    op.drop_column('todos', 'priority')