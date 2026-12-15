"""Create the deployment's initial administrator from its environment."""

from os import environ

from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.database import get_engine
from app.domain import UserRole
from app.models import User
from app.schemas import Registration
from app.services.auth import password_hasher


def main() -> None:
    try:
        account = Registration(
            name="Campus Moderator",
            email=environ["CAMPUS_ADMIN_EMAIL"],
            password=environ["CAMPUS_ADMIN_PASSWORD"],
        )
    except (KeyError, ValidationError):
        raise SystemExit("Set valid CAMPUS_ADMIN_EMAIL and CAMPUS_ADMIN_PASSWORD values.") from None
    if len(account.password) < 24:
        raise SystemExit("CAMPUS_ADMIN_PASSWORD must contain at least 24 characters.")

    email = account.email.casefold()
    with Session(get_engine()) as db:
        role = db.scalar(select(User.role).where(User.email == email))
        if role is None:
            db.execute(insert(User).values(
                name=account.name, email=email, role=UserRole.ADMIN,
                password_hash=password_hasher.hash(account.password),
            ).on_conflict_do_nothing(index_elements=[User.email]))
            role = db.scalar(select(User.role).where(User.email == email))
        if role != UserRole.ADMIN:
            raise SystemExit("The bootstrap email already belongs to a student account.")
        db.commit()


if __name__ == "__main__":
    main()
