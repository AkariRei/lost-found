from datetime import UTC, datetime, timedelta

import jwt
from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.config import get_settings
from app.errors import ApiError
from app.models import User
from app.schemas import Credentials, Registration, Token

password_hasher = PasswordHash.recommended()
dummy_hash = password_hasher.hash("dummy-password-only-for-timing")
issuer = "campus-lost-and-found"


def unauthorized(message: str = "Жүйеге қайта кіріңіз.", *, code: str = "unauthorized") -> ApiError:
    return ApiError(401, code, message, headers={"WWW-Authenticate": "Bearer"})


def register(db: Session, data: Registration) -> User:
    user = User(name=data.name, email=data.email.casefold(), password_hash=password_hasher.hash(data.password))
    db.add(user)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        if getattr(getattr(exc.orig, "diag", None), "constraint_name", None) == "users_email_key":
            raise ApiError(409, "email_registered", "Бұл email бұрын тіркелген.") from exc
        raise
    db.refresh(user)
    return user


def login(db: Session, data: Credentials) -> Token:
    user = db.scalar(select(User).where(User.email == data.email.casefold()))
    valid_password = password_hasher.verify(data.password, user.password_hash if user else dummy_hash)
    if user is None or not valid_password:
        raise unauthorized("Email немесе құпиясөз қате.", code="invalid_credentials")

    settings = get_settings()
    now = datetime.now(UTC)
    token = jwt.encode(
        {
            "sub": str(user.id),
            "iss": issuer,
            "iat": now,
            "exp": now + timedelta(minutes=settings.access_token_minutes),
        },
        settings.jwt_secret.get_secret_value(),
        algorithm="HS256",
    )
    return Token(access_token=token, user=user)


def authenticate(db: Session, token: str) -> User:
    try:
        payload = jwt.decode(
            token,
            get_settings().jwt_secret.get_secret_value(),
            algorithms=["HS256"],
            issuer=issuer,
            options={"require": ["sub", "iss", "iat", "exp"]},
        )
        user_id = int(payload["sub"])
    except (jwt.InvalidTokenError, ValueError, TypeError) as exc:
        raise unauthorized() from exc
    user = db.get(User, user_id)
    if user is None:
        raise unauthorized()
    return user
