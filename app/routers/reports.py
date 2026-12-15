from fastapi import APIRouter

from app.database import DB
from app.dependencies import AdminUser, CurrentUser
from app.domain import ReportStatus
from app.schemas import DbId,ModerationActivity, ModerationReport, ReportInput, ReportReview, ReportView
from app.services import moderation

router = APIRouter(tags=["Moderation"])


@router.post("/items/{item_id}/reports", response_model=ReportView, status_code=201)
def report_item(item_id: DbId, data: ReportInput, db: DB, user: CurrentUser):
    return moderation.create_report(db, item_id, data, user)


@router.get("/admin/reports", response_model=list[ModerationReport])
def list_reports(db: DB, admin: AdminUser, status: ReportStatus | None = None):
    return moderation.list_reports(db, status)


@router.get("/admin/activity", response_model=ModerationActivity)
def get_activity(db: DB, admin: AdminUser):
    return moderation.activity(db)


@router.patch("/admin/reports/{report_id}", response_model=ReportView)
def review_report(report_id: DbId, data: ReportReview, db: DB, admin: AdminUser):
    return moderation.review_report(db, report_id, data.decision, admin)
