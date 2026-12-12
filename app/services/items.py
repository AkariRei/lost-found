from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session, joinedload

from app.domain import Category, ItemKind, ItemStatus, Location
from app.errors import ApiError
from app.models import DropoffPoint, Item, User
from app.schemas import ItemInput


def get(db: Session, item_id: int, *, lock: bool = False, with_dropoff: bool = False) -> Item:
    query = select(Item).where(Item.id == item_id, Item.hidden_at.is_(None))
    if with_dropoff:
        query = query.options(joinedload(Item.dropoff_point))
    if lock:
        query = query.with_for_update(of=Item)
    item = db.scalar(query)
    if item is None:
        raise ApiError(404, "item_missing", "Хабарландыру табылмады.")
    return item


def require_author(item: Item, user: User) -> None:
    if item.author_id != user.id:
        raise ApiError(403, "not_author", "Бұл әрекет хабарландыру авторына ғана қолжетімді.")


def catalog(
    db: Session,
    *,
    kind: ItemKind | None,
    location: Location | None,
    category: Category | None,
    status: ItemStatus | None,
    search: str | None,
    author_id: int | None,
    skip: int,
    limit: int,
) -> tuple[list[Item], int]:
    filters = [Item.hidden_at.is_(None)]
    filters.extend(
        column == value
        for column, value in (
            (Item.kind, kind),
            (Item.location, location),
            (Item.category, category),
            (Item.status, status),
            (Item.author_id, author_id),
        )
        if value is not None
    )
    if search and search.strip():
        search = search.strip()
        filters.append(or_(
            Item.title.icontains(search, autoescape=True),
            Item.description.icontains(search, autoescape=True),
        ))

    total = db.scalar(select(func.count()).select_from(Item).where(*filters)) or 0
    query = (
        select(Item)
        .where(*filters)
        .order_by(Item.created_at.desc(), Item.id.desc())
        .offset(skip)
        .limit(limit)
    )
    return list(db.scalars(query)), total


def validate_dropoff(db: Session, data: ItemInput) -> None:
    if data.dropoff_point_id is None:
        return
    if data.kind != ItemKind.FOUND:
        raise ApiError(422, "dropoff_for_found", "Тапсыру орны табылған затқа ғана таңдалады.")
    if db.get(DropoffPoint, data.dropoff_point_id) is None:
        raise ApiError(422, "dropoff_missing", "Таңдалған тапсыру орны табылмады.")


def create(db: Session, data: ItemInput, user: User) -> Item:
    validate_dropoff(db, data)
    item = Item(**data.model_dump(), author_id=user.id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def edit(db: Session, item_id: int, data: ItemInput, user: User) -> Item:
    item = get(db, item_id, lock=True)
    require_author(item, user)
    validate_dropoff(db, data)
    if item.title != data.title or item.category != data.category:
        item.image_key = None
    changes = data.model_dump()
    if data.kind == ItemKind.FOUND and "dropoff_point_id" not in data.model_fields_set:
        changes.pop("dropoff_point_id")
    for field, value in changes.items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


def remove(db: Session, item_id: int, user: User) -> None:
    item = get(db, item_id, lock=True)
    require_author(item, user)
    db.delete(item)
    db.commit()
