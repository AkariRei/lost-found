"""Add campus drop-off points and an optional reference on found items."""

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision = "0002_dropoff_points"
down_revision = "0001_campus"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "dropoff_points",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("code", sa.String(32), nullable=False, unique=True),
        sa.Column("location", sa.String(20), nullable=False),
        sa.Column("name", postgresql.JSONB(), nullable=False),
        sa.Column("directions", postgresql.JSONB(), nullable=False),
        sa.Column("hours", postgresql.JSONB(), nullable=False),
        sa.Column("is_demo", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.add_column("items", sa.Column("dropoff_point_id", sa.Integer(), nullable=True))
    op.create_foreign_key(
        "fk_items_dropoff_point", "items", "dropoff_points", ["dropoff_point_id"], ["id"],
        ondelete="SET NULL",
    )
    op.create_check_constraint(
        "ck_items_dropoff_found", "items", "dropoff_point_id IS NULL OR kind = 'found'",
    )
    op.create_index("ix_items_dropoff_point_id", "items", ["dropoff_point_id"])


def downgrade() -> None:
    op.drop_index("ix_items_dropoff_point_id", table_name="items")
    op.drop_constraint("ck_items_dropoff_found", "items", type_="check")
    op.drop_constraint("fk_items_dropoff_point", "items", type_="foreignkey")
    op.drop_column("items", "dropoff_point_id")
    op.drop_table("dropoff_points")
