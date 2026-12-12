"""Promote an existing account using the configured database."""

import argparse

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_engine
from app.domain import UserRole
from app.models import User


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("email", help="Email of an account already registered on the site")
    args = parser.parse_args()
    with Session(get_engine()) as db:
        user = db.scalar(select(User).where(User.email == args.email.strip().casefold()))
        if user is None:
            parser.error("No registered account uses this email.")
        user.role = UserRole.ADMIN
        db.commit()
    print("Administrator role saved.")


if __name__ == "__main__":
    main()
