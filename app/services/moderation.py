from datetime import UTC, datetime, timedelta

from sqlalchemy import func, select, update
from sqlalchemy.orm import Session

from app.domain import ReportDecision, ReportStatus
from app.errors import ApiError
from app.models import Item, Report, User
from app.schemas import ModerationActivity, ModerationReport, ReportInput, ReportView
from app.services import items


def create_report(db: Session, item_id: int, data: ReportInput, user: User) -> Report:
    items.get(db, item_id, lock=True)
    duplicate = db.scalar(select(Report.id).where(
        Report.item_id == item_id, Report.reporter_id == user.id, Report.status == ReportStatus.PENDING,
    ))
    if duplicate is not None:
        raise ApiError(409, "report_duplicate", "Бұл хабарландыруға жіберген шағымыңыз әлі қаралуда.")

    report = Report(item_id=item_id, reporter_id=user.id, reason=data.reason, details=data.details or None)
    db.add(report)
    db.commit()
    db.refresh(report)
    return report


def list_reports(db: Session, status: ReportStatus | None) -> list[ModerationReport]:
    query = select(Report, Item.title, Item.description).outerjoin(Item, Item.id == Report.item_id)
    if status is not None:
        query = query.where(Report.status == status)
    rows = db.execute(query.order_by(Report.created_at.desc(), Report.id.desc()))
    return [
        ModerationReport(
            id=report.id, status=report.status, item_id=report.item_id, item_title=title,
            item_description=description, reason=report.reason, details=report.details,
            created_at=report.created_at, reviewed_at=report.reviewed_at, reviewed_by=report.reviewed_by,
        )
        for report, title, description in rows
    ]


def activity(db: Session) -> ModerationActivity:
    since = datetime.now(UTC) - timedelta(days=7)
    counts = db.execute(select(
        select(func.count()).select_from(User).scalar_subquery().label("users"),
        select(func.count()).select_from(Item).where(Item.created_at >= since).scalar_subquery().label("recent_items"),
        select(func.count()).select_from(Report)
        .where(Report.status == ReportStatus.PENDING).scalar_subquery().label("pending_reports"),
        select(func.count()).select_from(Item)
        .where(Item.hidden_at.is_not(None)).scalar_subquery().label("hidden_items"),
    )).mappings().one()
    return ModerationActivity.model_validate(dict(counts))


def review_report(db: Session, report_id: int, decision: ReportDecision, admin: User) -> ReportView:
    reference = db.execute(select(Report.item_id).where(Report.id == report_id)).one_or_none()
    if reference is None:
        raise ApiError(404, "report_missing", "Шағым табылмады.")

    # Lock the listing before the report, as creation and item deletion do.
    item = None
    if reference.item_id is not None:
        item = db.scalar(select(Item).where(Item.id == reference.item_id).with_for_update())
    report = db.scalar(select(Report).where(Report.id == report_id).with_for_update())
    if report.status != ReportStatus.PENDING:
        raise ApiError(409, "report_reviewed", "Бұл шағым қаралып қойған.")

    reviewed_at = datetime.now(UTC)
    if decision == ReportDecision.HIDE:
        if item is None:
            raise ApiError(409, "report_item_removed", "Хабарландыру өшірілген. Шағымды жабуға болады.")
        item.hidden_at = item.hidden_at or reviewed_at
        status = ReportStatus.HIDDEN
        targets = (Report.item_id == item.id, Report.status == ReportStatus.PENDING)
    else:
        status = ReportStatus.DISMISSED
        targets = (Report.id == report_id,)

    db.execute(update(Report).where(*targets).values(
        status=status, reviewed_by=admin.id, reviewed_at=reviewed_at,
    ))
    db.commit()
    return ReportView(id=report_id, status=status)
