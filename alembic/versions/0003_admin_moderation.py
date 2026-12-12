"""Add moderator roles, listing visibility, and reports."""

import sqlalchemy as sa
from alembic import op

revision = "0003_admin_moderation"
down_revision = "0002_dropoff_points"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("users", sa.Column("role", sa.String(12), server_default="student", nullable=False))
    op.create_check_constraint("ck_users_role", "users", "role IN ('student', 'admin')")
    op.add_column("items", sa.Column("hidden_at", sa.DateTime(timezone=True)))
    op.create_table(
        "reports",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("item_id", sa.Integer(), sa.ForeignKey("items.id", ondelete="SET NULL")),
        sa.Column("reporter_id", sa.Integer(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("reason", sa.String(20), nullable=False),
        sa.Column("details", sa.Text()),
        sa.Column("status", sa.String(12), server_default="pending", nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("reviewed_by", sa.Integer(), sa.ForeignKey("users.id")),
        sa.Column("reviewed_at", sa.DateTime(timezone=True)),
        sa.CheckConstraint("reason IN ('spam', 'inappropriate', 'personal_data', 'other')", name="ck_reports_reason"),
        sa.CheckConstraint("status IN ('pending', 'dismissed', 'hidden')", name="ck_reports_status"),
    )
    op.create_index("ix_reports_status_created_at", "reports", ["status", "created_at"])
    op.create_index(
        "uq_reports_pending_reporter_item", "reports", ["item_id", "reporter_id"], unique=True,
        postgresql_where=sa.text("status = 'pending'"),
    )


def downgrade() -> None:
    op.drop_table("reports")
    op.drop_column("items", "hidden_at")
    op.drop_constraint("ck_users_role", "users", type_="check")
    op.drop_column("users", "role")
