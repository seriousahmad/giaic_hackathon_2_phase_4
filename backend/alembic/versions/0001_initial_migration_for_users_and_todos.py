"""Initial migration for users and todos

Revision ID: 0001
Revises:
Create Date: 2026-01-20 10:00:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes
import uuid


# revision identifiers, used by Alembic.
revision: str = '0001'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create users table
    op.create_table('users',
        sa.Column('id', sqlmodel.sql.sqltypes.GUID(), nullable=False),
        sa.Column('email', sa.VARCHAR(length=255), nullable=False),
        sa.Column('name', sa.VARCHAR(length=255), nullable=True),
        sa.Column('hashed_password', sa.VARCHAR(length=255), nullable=True),
        sa.Column('provider', sa.VARCHAR(length=50), nullable=True),
        sa.Column('provider_id', sa.VARCHAR(length=255), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email')
    )

    # Create todos table
    op.create_table('todos',
        sa.Column('id', sqlmodel.sql.sqltypes.GUID(), nullable=False),
        sa.Column('title', sa.VARCHAR(length=255), nullable=False),
        sa.Column('description', sa.TEXT(), nullable=True),
        sa.Column('completed', sa.Boolean(), nullable=False),
        sa.Column('user_id', sqlmodel.sql.sqltypes.GUID(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # Create auth_sessions table
    op.create_table('auth_sessions',
        sa.Column('id', sqlmodel.sql.sqltypes.GUID(), nullable=False),
        sa.Column('user_id', sqlmodel.sql.sqltypes.GUID(), nullable=False),
        sa.Column('token_hash', sa.VARCHAR(length=255), nullable=False),
        sa.Column('expires_at', sa.DateTime(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['user_id'], ['users.id']),
        sa.PrimaryKeyConstraint('id')
    )

    # Create indexes
    op.create_index('idx_todos_user_id', 'todos', ['user_id'])
    op.create_index('idx_todos_completed', 'todos', ['completed'])
    op.create_index('idx_users_provider_id', 'users', ['provider', 'provider_id'])
    op.create_index('idx_users_email', 'users', ['email'])


def downgrade() -> None:
    # Drop indexes
    op.drop_index('idx_users_email', table_name='users')
    op.drop_index('idx_users_provider_id', table_name='users')
    op.drop_index('idx_todos_completed', table_name='todos')
    op.drop_index('idx_todos_user_id', table_name='todos')

    # Drop tables
    op.drop_table('auth_sessions')
    op.drop_table('todos')
    op.drop_table('users')