from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.database import DB
from app.domain import UserRole
from app.errors import ApiError
from app.models import User
from app.services.auth import authenticate, unauthorized

Bearer = Annotated[HTTPAuthorizationCredentials | None, Depends(HTTPBearer(auto_error=False))]


def optional_user(db: DB, credential: Bearer) -> User | None:
    if credential is None:
        return None
    return authenticate(db, credential.credentials)


OptionalUser = Annotated[User | None, Depends(optional_user)]


def current_user(user: OptionalUser) -> User:
    if user is None:
        raise unauthorized()
    return user


CurrentUser = Annotated[User, Depends(current_user)]


def require_admin(user: CurrentUser) -> User:
    if user.role != UserRole.ADMIN:
        raise ApiError(403, "admin_required", "Бұл бөлім әкімшіге ғана қолжетімді.")
    return user


AdminUser = Annotated[User, Depends(require_admin)]
