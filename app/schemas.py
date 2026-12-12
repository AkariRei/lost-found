from datetime import date, datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints

from app.domain import Category, ClaimDecision, ClaimStatus, ItemKind, ItemStatus, Location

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
    dropoff_point_id: Annotated[int, Field(gt=0)] | None = None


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
