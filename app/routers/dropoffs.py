from fastapi import APIRouter
from sqlalchemy import select

from app.database import DB
from app.models import DropoffPoint
from app.schemas import DropoffPointView

router = APIRouter(prefix="/dropoff-points", tags=["Drop-off points"])


@router.get("", response_model=list[DropoffPointView])
def list_dropoff_points(db: DB):
    return db.scalars(select(DropoffPoint).order_by(DropoffPoint.id)).all()
