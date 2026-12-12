from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.domain import ClaimDecision, ClaimStatus, ItemStatus
from app.errors import ApiError
from app.models import Claim, Item, User
from app.schemas import ClaimView, IncomingClaim, SentClaim
from app.services import items


def create(db: Session, item_id: int, message: str, user: User) -> Claim:
    item = items.get(db, item_id, lock=True)
    if item.author_id == user.id:
        raise ApiError(403, "own_claim", "Өз хабарландыруыңызға өтініш жібере алмайсыз.")
    if item.status != ItemStatus.OPEN:
        raise ApiError(409, "item_returned", "Зат қайтарылған. Өтініштер жабық.")
    existing = db.scalar(select(Claim.id).where(
        Claim.item_id == item_id,
        Claim.requester_id == user.id,
        Claim.status == ClaimStatus.PENDING,
    ))
    if existing is not None:
        raise ApiError(409, "duplicate_claim", "Осы затқа жіберілген өтінішіңіз әлі қаралуда.")

    claim = Claim(item_id=item.id, requester_id=user.id, message=message)
    db.add(claim)
    db.commit()
    db.refresh(claim)
    return claim


def incoming(db: Session, item_id: int, user: User) -> list[IncomingClaim]:
    item = items.get(db, item_id)
    items.require_author(item, user)
    rows = db.execute(
        select(Claim, User.name)
        .join(User, User.id == Claim.requester_id)
        .where(Claim.item_id == item_id)
        .order_by(Claim.created_at.desc(), Claim.id.desc())
    )
    return [
        IncomingClaim(**ClaimView.model_validate(claim).model_dump(), requester_name=name)
        for claim, name in rows
    ]


def sent(db: Session, user: User) -> list[SentClaim]:
    rows = db.execute(
        select(Claim, Item.title, Item.status)
        .join(Item, Item.id == Claim.item_id)
        .where(Claim.requester_id == user.id, Item.hidden_at.is_(None))
        .order_by(Claim.created_at.desc(), Claim.id.desc())
    )
    return [
        SentClaim(**ClaimView.model_validate(claim).model_dump(), item_title=title, item_status=status)
        for claim, title, status in rows
    ]


def decide(db: Session, item_id: int, claim_id: int, decision: ClaimDecision, user: User) -> Claim:
    # Every mutation uses the parent row as its lock, including new claims and deletion.
    item = items.get(db, item_id, lock=True)
    items.require_author(item, user)
    claim = db.scalar(select(Claim).where(Claim.id == claim_id, Claim.item_id == item_id))
    if claim is None:
        raise ApiError(404, "claim_missing", "Өтініш табылмады.")
    if item.status != ItemStatus.OPEN or claim.status != ClaimStatus.PENDING:
        raise ApiError(409, "claim_decided", "Өтінішке шешім бұрын қабылданған немесе зат қайтарылған.")

    if decision == ClaimDecision.ACCEPT:
        claim.status = ClaimStatus.ACCEPTED
        item.status = ItemStatus.RETURNED
        db.execute(
            update(Claim)
            .where(
                Claim.item_id == item_id,
                Claim.id != claim_id,
                Claim.status == ClaimStatus.PENDING,
            )
            .values(status=ClaimStatus.REJECTED)
        )
    else:
        claim.status = ClaimStatus.REJECTED
    db.commit()
    return claim
