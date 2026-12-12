from datetime import date, datetime

from sqlalchemy import CheckConstraint, Date, DateTime, ForeignKey, Index, String, Text, false, func, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from app.domain import ClaimStatus, ItemStatus, ReportStatus, UserRole


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    __table_args__ = (CheckConstraint("role IN ('student', 'admin')", name="ck_users_role"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80))
    email: Mapped[str] = mapped_column(String(254), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(12), server_default=UserRole.STUDENT)


class DropoffPoint(Base):
    __tablename__ = "dropoff_points"

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(32), unique=True)
    location: Mapped[str] = mapped_column(String(20))
    name: Mapped[dict[str, str]] = mapped_column(JSONB)
    directions: Mapped[dict[str, str]] = mapped_column(JSONB)
    hours: Mapped[dict[str, str]] = mapped_column(JSONB)
    is_demo: Mapped[bool] = mapped_column(server_default=false())


class Item(Base):
    __tablename__ = "items"
    __table_args__ = (
        CheckConstraint("kind IN ('lost', 'found')", name="ck_item_kind"),
        CheckConstraint("status IN ('open', 'returned')", name="ck_item_status"),
        CheckConstraint("dropoff_point_id IS NULL OR kind = 'found'", name="ck_items_dropoff_found"),
        Index("ix_items_location_category", "location", "category"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(Text)
    kind: Mapped[str] = mapped_column(String(10))
    category: Mapped[str] = mapped_column(String(20))
    location: Mapped[str] = mapped_column(String(20))
    event_date: Mapped[date] = mapped_column(Date)
    status: Mapped[str] = mapped_column(String(12), server_default=ItemStatus.OPEN)
    image_key: Mapped[str | None] = mapped_column(String(20))
    dropoff_point_id: Mapped[int | None] = mapped_column(
        ForeignKey("dropoff_points.id", name="fk_items_dropoff_point", ondelete="SET NULL"),
        index=True,
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    hidden_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    dropoff_point: Mapped[DropoffPoint | None] = relationship()


class Claim(Base):
    __tablename__ = "claims"
    __table_args__ = (
        CheckConstraint("status IN ('pending', 'accepted', 'rejected')", name="ck_claim_status"),
        Index(
            "uq_claim_pending_per_requester",
            "item_id",
            "requester_id",
            unique=True,
            postgresql_where=text("status = 'pending'"),
        ),
        Index(
            "uq_claim_accepted_per_item",
            "item_id",
            unique=True,
            postgresql_where=text("status = 'accepted'"),
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    item_id: Mapped[int] = mapped_column(ForeignKey("items.id", ondelete="CASCADE"), index=True)
    requester_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    message: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(12), server_default=ClaimStatus.PENDING)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class Report(Base):
    __tablename__ = "reports"
    __table_args__ = (
        CheckConstraint("reason IN ('spam', 'inappropriate', 'personal_data', 'other')", name="ck_reports_reason"),
        CheckConstraint("status IN ('pending', 'dismissed', 'hidden')", name="ck_reports_status"),
        Index("ix_reports_status_created_at", "status", "created_at"),
        Index(
            "uq_reports_pending_reporter_item",
            "item_id",
            "reporter_id",
            unique=True,
            postgresql_where=text("status = 'pending'"),
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    item_id: Mapped[int | None] = mapped_column(ForeignKey("items.id", ondelete="SET NULL"))
    reporter_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    reason: Mapped[str] = mapped_column(String(20))
    details: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(12), server_default=ReportStatus.PENDING)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    reviewed_by: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
