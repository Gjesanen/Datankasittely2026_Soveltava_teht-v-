"""create game tables

Revision ID: 2fe80031da42
Revises: 
Create Date: 2026-12-05 12:01:13.837291

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2fe80031da42'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table(
        "games",
        sa.Column("app_id", sa.Integer, primary_key=True, nullable=True),
        sa.Column("name", sa.Text),
        sa.Column("release_date", sa.Text),
        sa.Column("price", sa.Float),
        sa.Column("positive", sa.Integer),
        sa.Column("negative", sa.Integer),
    )
    op.create_table(
        "genres",
        sa.Column("genre_id", sa.Integer, primary_key=True, nullable=True),
        sa.Column("name", sa.Text, nullable=False, unique=True),
    )
    op.create_table(
        "game_genres",
        sa.Column(
            "app_id", sa.Integer, sa.ForeignKey("games.app_id"),
            primary_key=True, nullable=True,
        ),
        sa.Column(
            "genre_id", sa.Integer, sa.ForeignKey("genres.genre_id"),
            primary_key=True, nullable=True,
        ),
    )


def downgrade():
    op.drop_table("game_genres")
    op.drop_table("genres")
    op.drop_table("games")
