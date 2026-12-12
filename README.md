
# Campus Lost & Found

**CSS 225 — Web Programming Fundamentals**  
**Final Project | Topic 1 — Campus Lost and Found**

## Project Overview

Campus Lost & Found is a responsive university web application designed to help students report lost and found belongings, discover relevant announcements, and safely return items to their owners.

The application connects a vanilla JavaScript frontend to a FastAPI backend and a persistent PostgreSQL database. It provides secure authentication, announcement management, search and filtering, and a complete item claim workflow.

![Campus Lost & Found](frontend/assets/campus-hero.webp)

## Features

### Core Features

- User registration, login and logout.
- Secure JWT-based authentication.
- Full CRUD operations for lost and found announcements.
- Announcement ownership verification.
- Item details and category-based filtering.
- Search by title and description.
- Location and announcement type filters.
- Claim submission and management.
- Claim acceptance and rejection.
- Automatic item status updates after claim acceptance.
- Personal dashboard for announcements and claims.
- Persistent PostgreSQL database storage.
- Responsive design for desktop and mobile devices.
- Loading, success, empty and error states.

### Additional Features

- Multilingual interface: English, Kazakh and Russian.
- Light and dark themes.
- Saved language and theme preferences.
- Server-side pagination.
- Debounced search with a 250 ms delay.
- Frequently asked questions (FAQ).
- Backend drop-off point directory.
- Transaction-safe claim management.
- Database-level duplicate claim prevention.
- Docker Compose database configuration.
- Automated concurrency testing.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| API Communication | Fetch API, async/await, JSON |
| Backend | Python 3.11+, FastAPI, Uvicorn |
| Validation | Pydantic v2 |
| Database | PostgreSQL 17 |
| ORM | SQLAlchemy 2.x |
| Database Driver | psycopg 3 |
| Migrations | Alembic |
| Authentication | JWT, PyJWT |
| Password Hashing | Argon2id, pwdlib |
| Testing | pytest, HTTPX, FastAPI TestClient |
| Environment | Docker Compose |
| Version Control | Git, GitLab |

## System Architecture

The project follows a layered architecture that separates the user interface, API endpoints, validation, business logic and database operations.

```mermaid
flowchart LR
    A[HTML / CSS / JavaScript] -->|Fetch API| B[FastAPI Routers]
    B --> C[Pydantic Validation]
    C --> D[Business Services]
    D --> E[SQLAlchemy ORM]
    E --> F[(PostgreSQL)]
    G[Alembic Migrations] --> F
```

FastAPI serves both the frontend and backend API from the same origin.

PostgreSQL is the primary source of data. Browser storage is used only for authentication tokens and interface preferences.

## Project Structure

```text
project/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── dependencies.py
│   ├── domain.py
│   ├── errors.py
│   ├── models.py
│   ├── schemas.py
│   ├── routers/
│   └── services/
├── frontend/
│   ├── index.html
│   └── assets/
├── alembic/
│   └── versions/
├── scripts/
├── tests/
├── submission/
│   ├── ERD.md
│   └── CONTRIBUTIONS.md
├── compose.yaml
├── alembic.ini
├── .env.example
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
├── LICENSE
└── README.md
```

### Backend Responsibilities

| File / Directory | Responsibility |
|---|---|
| `main.py` | FastAPI application, static files and error handlers |
| `config.py` | Environment configuration |
| `database.py` | Database engine and session management |
| `dependencies.py` | Authentication dependencies |
| `domain.py` | Domain enumerations |
| `errors.py` | Application error handling |
| `models.py` | SQLAlchemy database models |
| `schemas.py` | Pydantic request and response validation |
| `routers/` | API endpoints |
| `services/` | Business logic and authorization |
| `alembic/` | Database schema migrations |
| `tests/` | Automated backend tests |
| `scripts/` | Database initialization and demonstration data |

## Installation and Setup

### Prerequisites

Make sure the following software is installed:

- Python 3.11 or newer
- Git
- Docker and Docker Compose, or PostgreSQL

### 1. Clone the Repository

```bash
git clone <your-gitlab-repository-url>
cd <repository-name>
```

### 2. Configure Environment Variables

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

Configure the environment variables inside the `.env` file.

| Variable | Description |
|---|---|
| `POSTGRES_USER` | PostgreSQL username |
| `POSTGRES_PASSWORD` | PostgreSQL password |
| `POSTGRES_DB` | Main database name |
| `POSTGRES_TEST_DB` | Separate testing database |
| `POSTGRES_PORT` | PostgreSQL port |
| `DATABASE_URL` | Main database connection URL |
| `TEST_DATABASE_URL` | Test database connection URL |
| `JWT_SECRET` | JWT signing secret |
| `ACCESS_TOKEN_MINUTES` | Access token expiration time |

Generate a secure JWT secret:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

The `.env` file must never be committed to Git.

### 3. Start PostgreSQL

```bash
docker compose up -d --wait postgres
```

Docker Compose initializes the main database and the separate testing database when using a fresh database volume.

### 4. Create a Virtual Environment

Windows:

```powershell
python -m venv .venv
```

Linux/macOS:

```bash
python3 -m venv .venv
```

### 5. Install Dependencies

Windows:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

Linux/macOS:

```bash
.venv/bin/python -m pip install -r requirements-dev.txt
```

### 6. Apply Database Migrations

Windows:

```powershell
.\.venv\Scripts\python.exe -m alembic upgrade head
```

Linux/macOS:

```bash
.venv/bin/python -m alembic upgrade head
```

### 7. Seed Demonstration Data (Optional)

Windows:

```powershell
.\.venv\Scripts\python.exe -m scripts.seed
```

Linux/macOS:

```bash
.venv/bin/python -m scripts.seed
```

### 8. Run the Application

Windows:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Linux/macOS:

```bash
.venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### Application URLs

| Resource | URL |
|---|---|
| Web Application | http://127.0.0.1:8000/ |
| Swagger API Documentation | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/api/health |

## Database Design

The application uses PostgreSQL with four relational database tables.

| Table | Description |
|---|---|
| `users` | Registered users and authentication information |
| `items` | Lost and found announcements |
| `claims` | Item ownership claims |
| `dropoff_points` | Campus drop-off locations |

### Entity Relationship Diagram

```mermaid
erDiagram
    USERS ||--o{ ITEMS : publishes
    USERS ||--o{ CLAIMS : submits
    ITEMS ||--o{ CLAIMS : receives
    DROPOFF_POINTS |o--o{ ITEMS : associated_with

    USERS {
        int id PK
        string name
        string email UK
        string password_hash
    }

    ITEMS {
        int id PK
        int author_id FK
        string title
        text description
        string kind
        string category
        string location
        date event_date
        string status
        string image_key
        int dropoff_point_id FK
        datetime created_at
    }

    CLAIMS {
        int id PK
        int item_id FK
        int requester_id FK
        text message
        string status
        datetime created_at
    }

    DROPOFF_POINTS {
        int id PK
        string code UK
        string location
        jsonb name
        jsonb directions
        jsonb hours
        boolean is_demo
    }
```

### Database Relationships

- One user can publish multiple announcements.
- One user can submit multiple claims.
- One announcement can receive multiple claims.
- One announcement can optionally be associated with a drop-off point.
- Deleting an announcement also deletes its associated claims.

Foreign keys maintain referential integrity, while unique indexes prevent duplicate pending claims and multiple accepted claims for the same item.

## Database Migrations

Alembic is used to manage database schema changes.

| Migration | Purpose |
|---|---|
| `0001_campus.py` | Creates the initial database schema |
| `0002_dropoff_points.py` | Adds the drop-off point directory |

Apply all migrations:

```bash
alembic upgrade head
```

Check the current migration:

```bash
alembic current
```

View migration history:

```bash
alembic history
```

## API Documentation

The backend provides RESTful API endpoints for authentication, announcements, claims and supporting resources.

Protected endpoints require the following HTTP header:

```http
Authorization: Bearer <access_token>
```

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register` | Register a new user |
| POST | `/api/auth/login` | Authenticate and receive JWT |
| GET | `/api/auth/me` | Retrieve authenticated user information |

### Announcements

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/items` | Retrieve announcements |
| GET | `/api/items/{item_id}` | Retrieve announcement details |
| POST | `/api/items` | Create an announcement |
| PUT | `/api/items/{item_id}` | Update an announcement |
| DELETE | `/api/items/{item_id}` | Delete an announcement |

Only the announcement author can update or delete their announcement.

### Claims

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/items/{item_id}/claims` | Submit a claim |
| GET | `/api/items/{item_id}/claims` | Retrieve incoming claims |
| PATCH | `/api/items/{item_id}/claims/{claim_id}` | Accept or reject a claim |
| GET | `/api/claims/mine` | Retrieve submitted claims |

### Supporting Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/dropoff-points` | Retrieve campus drop-off points |
| GET | `/api/health` | Check database connectivity |

### Search and Filtering

The announcement catalog supports the following query parameters:

| Parameter | Description |
|---|---|
| `q` | Search by title or description |
| `kind` | Lost or found announcement |
| `category` | Item category |
| `location` | Campus location |
| `status` | Announcement status |
| `mine` | Current user's announcements |
| `skip` | Pagination offset |
| `limit` | Number of returned announcements |

The default page size is 12, with a maximum of 60.

## Business Workflow

The main business workflow allows users to report belongings and manage their return through claims.

```mermaid
flowchart TD
    A[User publishes announcement] --> B[Announcement is open]
    B --> C[Another user submits claim]
    C --> D[Author reviews claim]
    D --> E{Author decision}
    E -->|Reject| F[Claim rejected]
    F --> B
    E -->|Accept| G[Claim accepted]
    G --> H[Item marked as returned]
    H --> I[Other pending claims rejected]
    I --> J[New claims prevented]
```

### Business Rules

1. Each announcement represents one item.
2. Only authenticated users can publish announcements.
3. Only the author can edit or delete an announcement.
4. Users cannot submit claims for their own announcements.
5. Users cannot submit duplicate pending claims for the same item.
6. Only the announcement author can accept or reject claims.
7. Only one claim can be accepted for each item.
8. Accepting a claim marks the item as returned.
9. Other pending claims are automatically rejected.
10. Returned items cannot receive additional claims.

### Status Management

Announcement statuses:

| Status | Description |
|---|---|
| `open` | Announcement is active |
| `returned` | Item has been successfully returned |

Claim statuses:

| Status | Description |
|---|---|
| `pending` | Waiting for the author's decision |
| `accepted` | Claim approved |
| `rejected` | Claim declined |

## Authentication and Security

### Password Hashing

User passwords are hashed using Argon2id before being stored in PostgreSQL.

Plaintext passwords are never stored in the database.

### JWT Authentication

After successful login, the backend generates a JWT access token.

The frontend includes this token in authenticated API requests. The backend verifies the token signature, issuer, expiration and required claims before allowing access to protected resources.

Frontend logout removes the stored access token.

### Authorization

Authentication and authorization are enforced on the backend.

The application does not trust user IDs or ownership information supplied by the frontend. User identity is obtained from the verified JWT.

Ownership checks prevent unauthorized users from modifying announcements or managing claims belonging to other users.

### Input Validation

Pydantic v2 validates incoming request data, including:

- Email addresses.
- Required fields.
- String lengths.
- Supported domain values.
- Unexpected request fields.

### Safe Data Rendering

User-generated announcement and claim content is rendered using JavaScript `textContent`, reducing the risk of cross-site scripting through these fields.

### Environment Security

Database credentials and JWT secrets are stored in environment variables.

The repository provides `.env.example` as a configuration template without requiring real production credentials.

## Concurrency and Data Consistency

Claim acceptance uses PostgreSQL row-level locking through `SELECT FOR UPDATE`.

This prevents competing requests from accepting multiple claims for the same announcement.

When a claim is accepted, the following operations occur within one database transaction:

1. The selected claim is marked as accepted.
2. The announcement is marked as returned.
3. Other pending claims are marked as rejected.

Database constraints provide additional protection against duplicate claims and multiple accepted claims.

This ensures consistent data even when multiple requests are processed concurrently.

## Frontend Features

The frontend is implemented using HTML, CSS and vanilla JavaScript without additional frontend frameworks.

### Responsive Design

The interface adapts to different screen sizes, including desktop and mobile devices.

### Multilingual Support

The application supports three languages:

- English
- Kazakh
- Russian

Users can switch between languages, and their selected preference is saved locally.

### Theme Management

The application provides light and dark themes.

The selected theme is preserved between browser sessions.

### Search and Pagination

Search requests use a 250 ms debounce to reduce unnecessary API calls while users are typing.

Server-side pagination limits the amount of data retrieved from PostgreSQL in a single request.

### User Feedback

The interface provides feedback for different application states:

- Loading states.
- Successful operations.
- Empty search results.
- Validation errors.
- Failed API requests.
- Unauthorized operations.

## Error Handling

The API uses standard HTTP status codes to communicate request results.

| Status Code | Meaning |
|---|---|
| 200 | Successful request |
| 201 | Resource successfully created |
| 401 | Authentication required or invalid |
| 403 | Access forbidden |
| 404 | Resource not found |
| 409 | Business rule or resource conflict |
| 422 | Request validation failed |
| 503 | Database connection unavailable |

The frontend checks HTTP response statuses and displays useful error messages.

Internal database errors and stack traces are not intentionally exposed to users.

## Automated Testing

The project includes 11 automated backend test functions implemented using pytest and FastAPI TestClient.

Tests use a separate PostgreSQL database configured through `TEST_DATABASE_URL`.

The testing configuration creates an isolated temporary database schema, applies migrations, resets test data between tests and removes the temporary schema afterward.

### Test Coverage

| Test Area | Covered Functionality |
|---|---|
| Registration | Successful user registration |
| Password Security | Password hashing |
| Duplicate Registration | Duplicate email rejection |
| Login | Successful authentication |
| JWT | Access token verification |
| Protected Endpoints | Unauthenticated request rejection |
| CRUD | Announcement creation and management |
| Filtering | Catalog search and filters |
| Authorization | Unauthorized modification rejection |
| Validation | Invalid input and forged ownership rejection |
| Drop-off Points | Drop-off association validation |
| Claims | Claim acceptance and rejection |
| Concurrency | Prevention of multiple accepted claims |

### Running Tests

Windows:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Linux/macOS:

```bash
.venv/bin/python -m pytest -q
```

The test database must be different from the main application database.

### Manual Testing Checklist

- [ ] Register a new account.
- [ ] Log in and log out.
- [ ] Create a lost or found announcement.
- [ ] View announcement details.
- [ ] Edit an owned announcement.
- [ ] Delete an owned announcement.
- [ ] Search and filter announcements.
- [ ] Submit a claim from another account.
- [ ] Accept or reject a claim.
- [ ] Verify that accepted claims mark items as returned.
- [ ] Verify that returned items cannot receive new claims.
- [ ] Verify unauthorized modification rejection.
- [ ] Verify persistence after browser reload.
- [ ] Verify persistence after backend restart.
- [ ] Test language switching.
- [ ] Test light and dark themes.
- [ ] Test desktop and mobile layouts.

## Demonstration Accounts

After running the optional seed script, the following fictional accounts can be used for local demonstration.

| Email | Password | Purpose |
|---|---|---|
| `author@example.edu` | `CampusDemo225!` | Announcement author |
| `student@example.edu` | `CampusDemo225!` | Claim requester |

These accounts are intended only for local development and demonstration.

## Team Contributions

The project was developed collaboratively by a team of four students.

| Team Member | Responsibility Area | Actual Contribution | GitLab Evidence |
|---|---|---|---|
| Student 1 — Name | Database, SQLAlchemy, Alembic, ER diagram | TBD | TBD |
| Student 2 — Name | FastAPI, authentication, CRUD, claims | TBD | TBD |
| Student 3 — Name | HTML, CSS, responsive interface | TBD | TBD |
| Student 4 — Name | JavaScript integration, testing, documentation | TBD | TBD |

### Collaboration

Git and GitLab are used for version control and team collaboration.

The team follows a collaborative development workflow using branches, commits and merge requests.

Individual contributions should be documented through the corresponding GitLab commits and merge requests.

## AI-use Statement

AI tools were used during the development and documentation of this project.

OpenAI Codex provided substantial assistance with:

- Initial project architecture.
- Frontend implementation.
- FastAPI endpoints.
- SQLAlchemy database models.
- Database migrations.
- Automated tests.
- Submission materials.

ImageGen was used to generate the hero illustration.

ChatGPT assisted with preparing the English README based on the existing repository contents.

Each team member is responsible for reviewing, understanding, testing and explaining their submitted code during the project defence.

## Future Improvements

Possible future extensions include:

- Automatic matching of lost and found announcements.
- In-app notifications.
- Ownership verification questions.
- Campus analytics dashboard.
- Item activity history.
- Saved announcements.
- Administrative moderation.

These features are proposed improvements and are not presented as currently implemented functionality.

## Documentation

Additional project documentation:

- [Entity Relationship Diagram](submission/ERD.md)
- [Team Contributions and AI-use Statement](submission/CONTRIBUTIONS.md)
- [Defence Presentation](output/pdf/campus-lost-and-found-defence.pdf)
- [Interactive API Documentation](http://127.0.0.1:8000/docs)

## Acknowledgements

[Just Lost & Found](https://www.justlostandfound.com/) was used as a reference for the catalog and help-section structure.

## License

See the [LICENSE](LICENSE) file for licensing information.

---

**Campus Lost & Found**

CSS 225 — Web Programming Fundamentals

Final Project
