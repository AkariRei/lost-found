from fastapi import APIRouter

from app.database import DB
from app.dependencies import CurrentUser
from app.schemas import ClaimAction, ClaimInput, DbId, ClaimView, IncomingClaim, SentClaim
from app.services import claims

router = APIRouter(tags=["Claims"])


@router.get("/claims/mine", response_model=list[SentClaim])
def my_claims(db: DB, user: CurrentUser):
    return claims.sent(db, user)


@router.get("/items/{item_id}/claims", response_model=list[IncomingClaim])
def incoming_claims(item_id: DbId, db: DB, user: CurrentUser):
    return claims.incoming(db, item_id, user)


@router.post("/items/{item_id}/claims", response_model=ClaimView, status_code=201)
def create_claim(item_id: DbId, data: ClaimInput, db: DB, user: CurrentUser):
    return claims.create(db, item_id, data.message, user)


@router.patch("/items/{item_id}/claims/{claim_id}", response_model=ClaimView)
def decide_claim(item_id: DbId, claim_id: DbId, data: ClaimAction, db: DB, user: CurrentUser):
    return claims.decide(db, item_id, claim_id, data.decision, user)
