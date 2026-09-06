"""Allow ticket attachments on travel legs.

Revision ID: 0010
Revises: 0009
"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

revision: str = "0010"
down_revision: str | Sequence[str] | None = "0009"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    with op.batch_alter_table("activity_attachment") as batch:
        batch.alter_column("activity_id", existing_type=sa.Integer(), nullable=True)
        batch.add_column(sa.Column("leg_id", sa.Integer(), nullable=True))
        batch.create_foreign_key(
            "fk_activity_attachment_leg_id_wiki_leg",
            "wiki_leg",
            ["leg_id"],
            ["id"],
            ondelete="CASCADE",
        )
    op.create_index(
        op.f("ix_activity_attachment_leg_id"),
        "activity_attachment",
        ["leg_id"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(op.f("ix_activity_attachment_leg_id"), table_name="activity_attachment")
    op.execute("DELETE FROM activity_attachment WHERE leg_id IS NOT NULL")
    with op.batch_alter_table("activity_attachment") as batch:
        batch.drop_constraint("fk_activity_attachment_leg_id_wiki_leg", type_="foreignkey")
        batch.drop_column("leg_id")
        batch.alter_column("activity_id", existing_type=sa.Integer(), nullable=False)
