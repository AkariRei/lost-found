from typing import Annotated

from fastapi import APIRouter, Query

from app.database import DB
from app.dependencies import CurrentUser, OptionalUser
from app.domain import Category, ItemKind, ItemStatus, Location
from app.schemas import MAX_INT, DbId, ItemDetail, ItemInput, ItemPage, ItemView
from app.services import items
from app.services.auth import unauthorized

router = APIRouter(prefix="/items", tags=["Announcements"])


@router.get("", response_model=ItemPage)
def list_items(
    db: DB,
    user: OptionalUser,
    kind: ItemKind | None = None,
    location: Location | None = None,
    category: Category | None = None,
    status: ItemStatus | None = None,
    q: Annotated[str | None, Query(max_length=100)] = None,
    mine: bool = False,
    skip: Annotated[int, Query(ge=0, le=MAX_INT)] = 0,
    limit: Annotated[int, Query(ge=1, le=60)] = 12,
):
    if mine and user is None:
        raise unauthorized()
    author_id = user.id if mine and user is not None else None
    records, total = items.catalog(
        db, kind=kind, location=location, category=category, status=status, search=q,
        author_id=author_id, skip=skip, limit=limit,
    )
    return {"items": records, "total": total}


@router.get("/{item_id}", response_model=ItemDetail)
def get_item(item_id: DbId, db: DB):
    return items.get(db, item_id, with_dropoff=True)


@router.post("", response_model=ItemView, status_code=201)
def create_item(data: ItemInput, db: DB, user: CurrentUser):
    return items.create(db, data, user)


@router.put("/{item_id}", response_model=ItemView)
def edit_item(item_id: DbId, data: ItemInput, db: DB, user: CurrentUser):
    return items.edit(db, item_id, data, user)


@router.delete("/{item_id}", status_code=204)
def delete_item(item_id: DbId, db: DB, user: CurrentUser):
    items.remove(db, item_id, user)
