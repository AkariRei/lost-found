from fastapi import APIRouter

from app.database import DB
from app.dependencies import CurrentUser
from app.schemas import Credentials, PublicUser, Registration, Token
from app.services import auth

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=PublicUser, status_code=201)
def register(data: Registration, db: DB):
    return auth.register(db, data)


@router.post("/login", response_model=Token)
def login(data: Credentials, db: DB):
    return auth.login(db, data)


@router.get("/me", response_model=PublicUser)
def me(user: CurrentUser):
    return user
