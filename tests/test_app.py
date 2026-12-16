from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import DropoffPoint, User

password = "TestPassword225!"


def register(client, key="author"):
    return client.post("/api/auth/register", json={
        "name": "Campus " + key,
        "email": key + "@example.edu",
        "password": password,
    })


def login(client, key="author"):
    return client.post("/api/auth/login", json={"email": key + "@example.edu", "password": password})


def account(client, key="author"):
    assert register(client, key).status_code == 201
    response = login(client, key)
    assert response.status_code == 200
    return {"Authorization": "Bearer " + response.json()["access_token"]}


def item_data(**changes):
    return {
        "title": "Қара құлаққап",
        "description": "Кітапхананың екінші қабатында табылды.",
        "kind": "found",
        "category": "electronics",
        "location": "library",
        "event_date": "2026-12-10",
        **changes,
    }


def create_item(client, headers, **changes):
    response = client.post("/api/items", headers=headers, json=item_data(**changes))
    assert response.status_code == 201, response.text
    return response.json()


def claim(client, item_id, headers):
    return client.post(
        f"/api/items/{item_id}/claims",
        headers=headers,
        json={"message": "Құлаққаптың сыртында кішкентай ақ жапсырма бар."},
    )


def decision(client, item_id, claim_id, headers, action="accept"):
    return client.patch(
        f"/api/items/{item_id}/claims/{claim_id}", headers=headers, json={"decision": action},
    )


def test_registration_hashes_password_and_rejects_duplicate(client, test_engine):
    response = register(client)
    assert response.status_code == 201
    assert response.json()["email"] == "author@example.edu"
    assert "password_hash" not in response.json()
    with Session(test_engine) as db:
        user = db.scalar(select(User).where(User.email == "author@example.edu"))
        assert user.password_hash.startswith("$argon2id$")
        assert password not in user.password_hash
    assert register(client).status_code == 409


def test_login_and_token_verification(client):
    headers = account(client)
    assert client.get("/api/auth/me", headers=headers).json()["email"] == "author@example.edu"
    response = client.post("/api/auth/login", json={"email": "author@example.edu", "password": "wrong"})
    assert response.status_code == 401
    assert response.json()["code"] == "invalid_credentials"
    assert response.headers["www-authenticate"] == "Bearer"


def test_protected_routes_require_valid_authentication(client):
    assert client.post("/api/items", json=item_data()).status_code == 401
    assert client.get("/api/items?mine=true").status_code == 401
    assert client.get("/api/auth/me", headers={"Authorization": "Bearer broken"}).status_code == 401


def test_item_crud_and_filters(client):
    author = account(client)
    original = create_item(client, author)
    create_item(client, author, title="Кілттер", location="cafeteria", category="keys", kind="lost")
    item_id = original["id"]

    result = client.get("/api/items?location=library&category=electronics&kind=found")
    assert result.json()["total"] == 1
    assert result.json()["items"][0]["id"] == item_id
    assert client.get("/api/items", params={"q": "құлаққап"}).json()["total"] == 1
    assert client.get("/api/items?mine=true", headers=author).json()["total"] == 2
    assert client.get(f"/api/items/{item_id}").json()["title"] == original["title"]

    updated = client.put(
        f"/api/items/{item_id}", headers=author, json=item_data(title="Жаңартылған құлаққап"),
    )
    assert updated.status_code == 200
    assert client.get(f"/api/items/{item_id}").json()["title"] == "Жаңартылған құлаққап"
    assert client.delete(f"/api/items/{item_id}", headers=author).status_code == 204
    assert client.get(f"/api/items/{item_id}").status_code == 404


def make_dropoff_point(test_engine):
    with Session(test_engine, expire_on_commit=False) as db:
        point = DropoffPoint(
            code="test-main-desk",
            location="main",
            name={"kk": "Бас корпус үстелі", "ru": "Стойка главного корпуса", "en": "Main building desk"},
            directions={"kk": "1-қабат", "ru": "1-й этаж", "en": "First floor"},
            hours={"kk": "Дүйсенбі–жұма", "ru": "Понедельник–пятница", "en": "Monday–Friday"},
            is_demo=True,
        )
        db.add(point)
        db.commit()
        return point.id


def test_dropoff_directory_and_found_item_detail(client, test_engine):
    point_id = make_dropoff_point(test_engine)
    directory = client.get("/api/dropoff-points")
    assert directory.status_code == 200
    assert directory.json()[0]["name"]["en"] == "Main building desk"
    assert directory.json()[0]["is_demo"] is True

    author = account(client)
    item_id = create_item(client, author, dropoff_point_id=point_id)["id"]
    detail = client.get(f"/api/items/{item_id}").json()
    assert detail["location"] == "library"
    assert detail["dropoff_point_id"] == point_id
    assert detail["dropoff_point"]["location"] == "main"
    assert detail["dropoff_point"]["id"] == point_id

    edited = client.put(f"/api/items/{item_id}", headers=author, json=item_data(title="Edited headphones"))
    assert edited.status_code == 200
    assert edited.json()["dropoff_point_id"] == point_id

    cleared = client.put(f"/api/items/{item_id}", headers=author, json=item_data(dropoff_point_id=None))
    assert cleared.status_code == 200
    assert client.get(f"/api/items/{item_id}").json()["dropoff_point"] is None


def test_lost_items_and_missing_points_cannot_save_dropoff(client, test_engine):
    point_id = make_dropoff_point(test_engine)
    author = account(client)
    invalid = client.post("/api/items", headers=author, json=item_data(dropoff_point_id=point_id + 1))
    assert invalid.status_code == 422
    assert invalid.json()["code"] == "dropoff_missing"

    lost_with_point = client.post("/api/items", headers=author, json=item_data(kind="lost", dropoff_point_id=point_id))
    assert lost_with_point.status_code == 422
    assert lost_with_point.json()["code"] == "dropoff_for_found"

    item_id = create_item(client, author, dropoff_point_id=point_id)["id"]
    invalid_edit = client.put(
        f"/api/items/{item_id}", headers=author, json=item_data(kind="lost", dropoff_point_id=point_id),
    )
    assert invalid_edit.status_code == 422
    assert client.get(f"/api/items/{item_id}").json()["kind"] == "found"

    valid_edit = client.put(
        f"/api/items/{item_id}", headers=author, json=item_data(kind="lost", dropoff_point_id=None),
    )
    assert valid_edit.status_code == 200
    assert valid_edit.json()["dropoff_point_id"] is None


def test_non_owner_cannot_modify_item_or_read_incoming_claims(client):
    author = account(client)
    other = account(client, "student")
    item_id = create_item(client, author)["id"]
    assert client.put(f"/api/items/{item_id}", headers=other, json=item_data()).status_code == 403
    assert client.delete(f"/api/items/{item_id}", headers=other).status_code == 403
    assert client.get(f"/api/items/{item_id}/claims", headers=other).status_code == 403


def test_invalid_input_and_forged_ownership_rejected(client):
    author = account(client)
    assert client.post("/api/items", headers=author, json=item_data(title="  ")).status_code == 422
    assert client.post("/api/items", headers=author, json=item_data(author_id=42)).status_code == 422
    assert client.get("/api/items?location=unknown").status_code == 422
    invalid_registration = client.post("/api/auth/register", json={
        "email": "invalid@example.edu", "name": "Invalid Test Account", "password": "pr1v8",
    })
    assert invalid_registration.status_code == 422
    assert "pr1v8" not in invalid_registration.text


def test_author_accepts_one_claim_and_closes_others(client):
    author = account(client)
    student = account(client, "student")
    another = account(client, "other")
    item_id = create_item(client, author)["id"]
    first = claim(client, item_id, student)
    second = claim(client, item_id, another)
    assert first.status_code == second.status_code == 201
    duplicate = claim(client, item_id, student)
    assert duplicate.status_code == 409
    assert duplicate.json()["code"] == "duplicate_claim"
    assert claim(client, item_id, author).status_code == 403
    assert decision(client, item_id, first.json()["id"], student).status_code == 403
    assert decision(client, item_id, first.json()["id"], author).json()["status"] == "accepted"
    assert client.get(f"/api/items/{item_id}").json()["status"] == "returned"
    assert client.get("/api/claims/mine", headers=another).json()[0]["status"] == "rejected"
    assert client.get("/api/claims/mine", headers=student).json()[0]["status"] == "accepted"
    assert claim(client, item_id, another).status_code == 409
    assert decision(client, item_id, second.json()["id"], author).status_code == 409


def test_rejection_keeps_item_open_and_scope_uses_item_id(client):
    author = account(client)
    student = account(client, "student")
    item_id = create_item(client, author)["id"]
    other_id = create_item(client, author)["id"]
    claim_id = claim(client, item_id, student).json()["id"]
    assert decision(client, other_id, claim_id, author).status_code == 404
    assert decision(client, item_id, claim_id, author, "reject").json()["status"] == "rejected"
    assert client.get(f"/api/items/{item_id}").json()["status"] == "open"
    assert claim(client, item_id, student).status_code == 201


def test_concurrent_acceptance_keeps_one_winner(client):
    author = account(client)
    first_student = account(client, "student")
    second_student = account(client, "other")
    item_id = create_item(client, author)["id"]
    first_id = claim(client, item_id, first_student).json()["id"]
    second_id = claim(client, item_id, second_student).json()["id"]
    ready = Barrier(2, timeout=5)

    def accept(claim_id):
        ready.wait()
        return decision(client, item_id, claim_id, author).status_code

    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(accept, [first_id, second_id]))
    assert sorted(results) == [200, 409]
    claims = client.get(f"/api/items/{item_id}/claims", headers=author).json()
    assert sorted(entry["status"] for entry in claims) == ["accepted", "rejected"]
    assert client.get(f"/api/items/{item_id}").json()["status"] == "returned"


def moderator(client, test_engine):
    headers = account(client, "moderator")
    with Session(test_engine) as db:
        user = db.scalar(select(User).where(User.email == "moderator@example.edu"))
        user.role = "admin"
        db.commit()
    assert client.get("/api/auth/me", headers=headers).json()["role"] == "admin"
    return headers


def report(client, item_id, headers):
    return client.post(f"/api/items/{item_id}/reports", headers=headers, json={
        "reason": "spam", "details": "Unrelated promotional listing.",
    })


def test_moderation_endpoints_require_database_admin_role(client, test_engine):
    student = account(client, "student")
    assert client.get("/api/admin/reports").status_code == 401
    assert client.get("/api/admin/activity", headers=student).status_code == 403
    assert client.patch("/api/admin/reports/1", headers=student, json={"decision": "hide"}).status_code == 403
    assert client.get("/api/auth/me", headers=student).json()["role"] == "student"
    assert client.post("/api/auth/register", json={
        "name": "Fake moderator", "email": "fake@example.edu", "password": password, "role": "admin",
    }).status_code == 422
    admin = moderator(client, test_engine)
    assert client.get("/api/admin/reports", headers=admin).json() == []


def test_hiding_reported_listing_closes_reports_and_removes_public_access(client, test_engine):
    owner = account(client)
    student = account(client, "student")
    another = account(client, "another")
    admin = moderator(client, test_engine)
    item_id = create_item(client, owner)["id"]
    claim_id = claim(client, item_id, student).json()["id"]
    assert report(client, item_id, {}).status_code == 401
    first = report(client, item_id, student)
    assert first.status_code == 201
    assert report(client, item_id, another).status_code == 201
    assert report(client, item_id, student).status_code == 409
    report_id = first.json()["id"]
    queue = client.get("/api/admin/reports?status=pending", headers=admin).json()
    assert len(queue) == 2 and queue[0]["item_title"] == item_data()["title"]
    action = client.patch(f"/api/admin/reports/{report_id}", headers=admin, json={"decision": "hide"})
    assert action.status_code == 200 and action.json()["status"] == "hidden"
    assert client.get("/api/items?status=open").json()["total"] == 0
    assert client.get(f"/api/items/{item_id}").status_code == 404
    assert claim(client, item_id, another).status_code == 404
    assert decision(client, item_id, claim_id, owner).status_code == 404
    history = client.get("/api/admin/reports?status=hidden", headers=admin).json()
    assert len(history) == 2 and all(entry["reviewed_by"] and entry["reviewed_at"] for entry in history)
    activity = client.get("/api/admin/activity", headers=admin).json()
    assert activity == {"users": 4, "recent_items": 1, "pending_reports": 0, "hidden_items": 1}
    assert client.patch(f"/api/admin/reports/{report_id}", headers=admin, json={"decision": "hide"}).status_code == 409


def test_dismissing_report_keeps_listing_visible_and_deleted_listing_keeps_history(client, test_engine):
    owner = account(client)
    student = account(client, "student")
    admin = moderator(client, test_engine)
    item_id = create_item(client, owner)["id"]
    report_id = report(client, item_id, student).json()["id"]
    result = client.patch(f"/api/admin/reports/{report_id}", headers=admin, json={"decision": "dismiss"})
    assert result.status_code == 200 and result.json()["status"] == "dismissed"
    assert client.get(f"/api/items/{item_id}").status_code == 200

    pending_id = report(client, item_id, student).json()["id"]
    assert client.delete(f"/api/items/{item_id}", headers=owner).status_code == 204
    pending = client.get("/api/admin/reports?status=pending", headers=admin).json()
    assert pending[0]["id"] == pending_id and pending[0]["item_id"] is None
    assert client.patch(f"/api/admin/reports/{pending_id}", headers=admin, json={"decision": "hide"}).status_code == 409
    assert client.patch(f"/api/admin/reports/{pending_id}", headers=admin, json={"decision": "dismiss"}).status_code == 200



def test_too_large_numbers_are_rejected(client):
    author = account(client)
    huge = 99999999999999
    assert client.get(f"/api/items/{huge}").status_code == 422
    assert client.get("/api/items", params={"skip": huge}).status_code == 422
    response = client.post("/api/items", headers=author, json=item_data(dropoff_point_id=huge))
    assert response.status_code == 422
    assert client.get("/api/items/2147483647").status_code == 404


def test_null_characters_are_rejected(client):
    author = account(client)
    assert client.get("/api/items", params={"q": "a\0b"}).status_code == 422
    response = client.post("/api/items", headers=author, json=item_data(title="ab\0cd"))
    assert response.status_code == 422
    assert response.json()["code"] == "invalid_field"   
