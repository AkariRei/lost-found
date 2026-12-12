"""Add fictional accounts, announcements, and drop-off points to a local database."""

from datetime import date, timedelta

from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.database import get_engine
from app.domain import Category, ItemKind, Location
from app.models import DropoffPoint, Item, User
from app.services.auth import password_hasher

DEMO_PASSWORD = "CampusDemo225!"

DEMO_DROPOFFS = [
    {
        "code": "demo-library-desk",
        "location": Location.LIBRARY,
        "name": {
            "kk": "Кітапхана ақпарат үстелі",
            "ru": "Справочная стойка библиотеки",
            "en": "Library information desk",
        },
        "directions": {
            "kk": "1-қабат, кіреберістің оң жағында",
            "ru": "1-й этаж, справа от входа",
            "en": "First floor, to the right of the entrance",
        },
        "hours": {
            "kk": "Дүйсенбі–жұма, 09:00–18:00",
            "ru": "Понедельник–пятница, 09:00–18:00",
            "en": "Monday–Friday, 09:00–18:00",
        },
        "is_demo": True,
    },
    {
        "code": "demo-main-desk",
        "location": Location.MAIN,
        "name": {
            "kk": "Кампус қызмет көрсету үстелі",
            "ru": "Стойка обслуживания кампуса",
            "en": "Campus service desk",
        },
        "directions": {
            "kk": "Бас кіреберістегі холл, ақпарат үстелі",
            "ru": "Холл главного входа, информационная стойка",
            "en": "Main entrance lobby, information counter",
        },
        "hours": {
            "kk": "Дүйсенбі–жұма, 09:00–17:00",
            "ru": "Понедельник–пятница, 09:00–17:00",
            "en": "Monday–Friday, 09:00–17:00",
        },
        "is_demo": True,
    },
    {
        "code": "demo-dorm-desk",
        "location": Location.DORM,
        "name": {
            "kk": "Жатақхана қабылдау үстелі",
            "ru": "Стойка дежурного в общежитии",
            "en": "Residence hall reception",
        },
        "directions": {
            "kk": "1-қабат, кезекші үстелі",
            "ru": "1-й этаж, стойка дежурного",
            "en": "First floor, reception counter",
        },
        "hours": {
            "kk": "Күн сайын, 10:00–20:00",
            "ru": "Ежедневно, 10:00–20:00",
            "en": "Daily, 10:00–20:00",
        },
        "is_demo": True,
    },
]


def main() -> None:
    with Session(get_engine()) as db:
        db.execute(insert(DropoffPoint).on_conflict_do_nothing(index_elements=["code"]), DEMO_DROPOFFS)
        if db.scalar(select(User.id).where(User.email == "author@example.edu")) is not None:
            db.commit()
            print("Demo drop-off points are ready. Demo accounts already exist.")
            return

        author = User(name="Аружан Сәрсен", email="author@example.edu", password_hash=password_hasher.hash(DEMO_PASSWORD))
        student = User(name="Данияр Әлім", email="student@example.edu", password_hash=password_hasher.hash(DEMO_PASSWORD))
        db.add_all([author, student])
        db.flush()
        today = date.today()
        library_point = db.scalar(select(DropoffPoint.id).where(DropoffPoint.code == "demo-library-desk"))

        demo = [
            (student, "Жасыл су бөтелкесі", ItemKind.LOST, Category.ACCESSORIES, Location.SPORTS, None,
             "Спорт кешенінің киім ауыстыратын бөлмесінде қалып қойған болуы мүмкін."),
            (author, "Сұр шарф", ItemKind.FOUND, Category.CLOTHING, Location.CAFETERIA, None,
             "Асхананың терезе жақтағы үстелінен табылды. Иесі түсі мен матасын сипаттап өтініш бере алады."),
            (student, "Блокнот", ItemKind.LOST, Category.DOCUMENTS, Location.MAIN, None,
             "Крем түсті блокнот дәрістен кейін қалып қойған. Сыртында жазу жоқ."),
            (student, "Қара рюкзак", ItemKind.LOST, Category.ACCESSORIES, Location.MAIN, "backpack",
             "Бас корпустың екінші қабатындағы орындықта қалып қойған болуы мүмкін."),
            (author, "Сары баулы кілттер", ItemKind.FOUND, Category.KEYS, Location.CAFETERIA, "keys",
             "Асхана кіреберісінен сары бауы бар екі кілт табылды."),
            (author, "Қара құлаққап", ItemKind.FOUND, Category.ELECTRONICS, Location.LIBRARY, "headphones",
             "Кітапхананың оқу залында табылды. Өтініште құлаққаптың ерекше белгісін сипаттаңыз."),
        ]
        for index, (owner, title, kind, category, location, image, description) in enumerate(demo):
            db.add(Item(
                author_id=owner.id, title=title, kind=kind, category=category,
                location=location, image_key=image, description=description,
                dropoff_point_id=library_point if kind == ItemKind.FOUND and location == Location.LIBRARY else None,
                event_date=today - timedelta(days=(len(demo) - index - 1) // 2),
            ))
        db.commit()
        print("Demo accounts, announcements, and drop-off points are ready.")


if __name__ == "__main__":
    main()
