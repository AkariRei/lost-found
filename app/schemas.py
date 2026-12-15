from datetime import date, datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints

from app.domain import Category, ClaimDecision, ClaimStatus, ItemKind, ItemStatus, Location
from app.domain import ReportDecision, ReportReason, ReportStatus, UserRole


MAX_INT = 2_147_483_647
DbId = Annotated[int, Field(gt=0, le=MAX_INT)]
Name = Annotated[str, StringConstraints(strip_whitespace=True, min_length=2, max_length=80)]
Title = Annotated[str, StringConstraints(strip_whitespace=True, min_length=3, max_length=100)]
Description = Annotated[str, StringConstraints(strip_whitespace=True, min_length=10, max_length=1500)]
ClaimMessage = Annotated[str, StringConstraints(strip_whitespace=True, min_length=10, max_length=1000)]


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Credentials(Input):
    email: Annotated[EmailStr, Field(max_length=254)]
    password: Annotated[str, Field(min_length=1, max_length=128)]


class Registration(Credentials):
    name: Name
    password: Annotated[str, Field(min_length=8, max_length=128)]


class PublicUser(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    role: UserRole


class ReportInput(Input):
    reason: ReportReason
    details: Annotated[str, StringConstraints(strip_whitespace=True, max_length=1000)] | None = None


class ReportReview(Input):
    decision: ReportDecision


class ReportView(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: ReportStatus


class ModerationReport(ReportView):
    item_id: int | None
    item_title: str | None
    item_description: str | None
    reason: ReportReason
    details: str | None
    created_at: datetime
    reviewed_at: datetime | None
    reviewed_by: int | None


class ModerationActivity(BaseModel):
    users: int
    recent_items: int
    pending_reports: int
    hidden_items: int


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: PublicUser


class LocalizedText(BaseModel):
    kk: str
    ru: str
    en: str


class DropoffPointView(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    location: Location
    name: LocalizedText
    directions: LocalizedText
    hours: LocalizedText
    is_demo: bool


class ItemInput(Input):
    title: Title
    description: Description
    kind: ItemKind
    category: Category
    location: Location
    event_date: date
    dropoff_point_id: DbId | None = None


class ItemView(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    author_id: int
    title: str
    description: str
    kind: ItemKind
    category: Category
    location: Location
    event_date: date
    status: ItemStatus
    image_key: str | None
    dropoff_point_id: int | None
    created_at: datetime


class ItemDetail(ItemView):
    dropoff_point: DropoffPointView | None


class ItemPage(BaseModel):
    items: list[ItemView]
    total: int


class ClaimInput(Input):
    message: ClaimMessage


class ClaimAction(Input):
    decision: ClaimDecision


class ClaimView(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    item_id: int
    requester_id: int
    message: str
    status: ClaimStatus
    created_at: datetime


class IncomingClaim(ClaimView):
    requester_name: str


class SentClaim(ClaimView):
    item_title: str
    item_status: ItemStatus
