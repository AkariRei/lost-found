
# Campus Lost & Found

**CSS 225 — Web Programming Fundamentals**  
**Final Project | Topic 1 — Campus Lost and Found**

![Campus Lost & Found](frontend/assets/campus-hero.webp)

## 1. Project Overview

Campus Lost & Found is a responsive web application designed to help university students report lost and found belongings, search for missing items and safely return belongings to their owners.

Students can publish announcements, browse available items, submit ownership claims and manage their announcements through a personal dashboard.

The application also includes an administrative moderation system that allows administrators to review reported announcements and maintain a safe campus community.

The project uses HTML, CSS and vanilla JavaScript for the frontend, FastAPI for the backend and PostgreSQL for persistent data storage.

## 2. Problem and Solution

### Problem

Students frequently lose personal belongings on campus. Information about lost and found items is often distributed through different group chats, social media platforms or informal communication channels.

This makes it difficult to:

- Find relevant lost and found announcements.
- Contact the person who found an item.
- Track the status of missing belongings.
- Prevent duplicate or inappropriate announcements.
- Organize the return process.

### Solution

Campus Lost & Found provides a centralized platform where students can publish announcements, search for belongings, submit claims and manage the item return process.

### Target Audience

- University students.
- University staff.
- Campus administrators.
- Members of the university community.

## 3. Features

### Core Features

- User registration, login and logout.
- JWT-based authentication.
- Secure password hashing using Argon2id.
- Full CRUD operations for announcements.
- Lost and found announcement categories.
- Search by title and description.
- Filtering by category, location, type and status.
- Detailed announcement information.
- Item claim submission.
- Claim acceptance and rejection.
- Automatic item status updates.
- Personal dashboard for announcements and claims.
- Backend ownership verification.
- Persistent PostgreSQL database storage.
- Responsive desktop and mobile interface.
- Loading, success, empty and error states.

### Additional Features

- Multilingual interface: English, Kazakh and Russian.
- Light and dark themes.
- Saved language and theme preferences.
- Server-side pagination.
- Debounced search.
- Frequently asked questions (FAQ).
- Campus drop-off point directory.
- Administrative moderation dashboard.
- Announcement reporting system.
- Administrator activity statistics.
- Role-based access control.
- Duplicate claim and report prevention.
- Transaction-safe claim acceptance.
- Docker Compose configuration.
- Optional cloud deployment using Render.

## 4. Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| API Communication | Fetch API, async/await, JSON |
| Backend | Python 3.11+, FastAPI |
| ASGI Server | Uvicorn |
| Validation | Pydantic v2 |
| Database | PostgreSQL 17 |
| ORM | SQLAlchemy 2.x |
| Database Driver | psycopg 3 |
| Database Migrations | Alembic |
| Authentication | JWT, PyJWT |
| Password Hashing | Argon2id, pwdlib |
| Configuration | Pydantic Settings |
| Automated Testing | pytest, HTTPX, FastAPI TestClient |
| Local Database Environment | Docker Compose |
| Optional Deployment | Render |
| Version Control | Git, GitHub |

No frontend frameworks, external APIs or paid AI services are required to run the application.

## 5. System Architecture

The application follows a layered architecture that separates the user interface, API endpoints, validation, business logic and database operations.

```mermaid
flowchart LR
    A[HTML / CSS / JavaScript] -->|HTTP Requests| B[FastAPI Routers]
    B --> C[Pydantic Validation]
    C --> D[Business Services]
    D --> E[SQLAlchemy ORM]
    E --> F[(PostgreSQL)]
    G[Alembic Migrations] --> F
```

### Frontend

The frontend is responsible for displaying information, collecting user input, sending HTTP requests and updating the interface.

### Backend

FastAPI receives requests, validates input, verifies authentication, checks permissions and executes business logic.

### Database

PostgreSQL stores users, announcements, claims, drop-off points and moderation reports.

SQLAlchemy provides communication between Python and PostgreSQL.

### API Communication

The frontend communicates with the backend using the Fetch API and asynchronous JavaScript.

The backend returns JSON responses that are used to update the interface dynamically.

FastAPI serves both the frontend and backend API from the same origin.

## 6. Project Structure

```text
lost-found/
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
│   │   ├── auth.py
│   │   ├── items.py
│   │   ├── claims.py
│   │   ├── dropoffs.py
│   │   └── reports.py
│   └── services/
│       ├── auth.py
│       ├── items.py
│       ├── claims.py
│       └── moderation.py
├── frontend/
│   ├── index.html
│   └── assets/
│       ├── api.js
│       ├── app.js
│       ├── i18n.js
│       ├── moderation.js
│       ├── ui.js
│       ├── style.css
│       ├── campus-hero.webp
│       └── campus-mark.svg
├── alembic/
│   ├── env.py
│   └── versions/
│       ├── 0001_campus.py
│       ├── 0002_dropoff_points.py
│       └── 0003_admin_moderation.py
├── scripts/
│   ├── bootstrap_admin.py
│   ├── create-test-db.sh
│   ├── prepare_local_db.py
│   ├── seed.py
│   ├── set_admin.py
│   └── start-local.ps1
├── tests/
│   ├── conftest.py
│   └── test_app.py
├── submission/
│   ├── ERD.md
│   └── CONTRIBUTIONS.md
├── compose.yaml
├── render.yaml
├── alembic.ini
├── .env.example
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
├── LICENSE
└── README.md
```

### Backend Responsibilities

| File or Directory | Responsibility |
|---|---|
| `main.py` | Initializes FastAPI, registers routers and serves frontend files |
| `config.py` | Loads environment variables and application settings |
| `database.py` | Configures database connections and sessions |
| `dependencies.py` | Provides authentication and authorization dependencies |
| `domain.py` | Defines roles, categories, statuses and permitted values |
| `errors.py` | Defines application-specific errors |
| `models.py` | Defines SQLAlchemy database models |
| `schemas.py` | Validates requests and defines response structures |
| `routers/` | Defines API endpoints |
| `services/` | Implements business logic |
| `alembic/` | Manages database migrations |
| `tests/` | Contains automated backend tests |
| `scripts/` | Contains setup and administration utilities |

### Frontend Responsibilities

| File | Responsibility |
|---|---|
| `index.html` | Main application structure |
| `style.css` | Styling, responsive layouts and themes |
| `api.js` | HTTP requests and API communication |
| `app.js` | Main application logic and event handling |
| `i18n.js` | English, Kazakh and Russian translations |
| `moderation.js` | Administrative moderation interface |
| `ui.js` | Supporting user interface functions |

## 7. Installation and Setup

### Prerequisites

Install the following software:

- Python 3.11 or newer.
- Git.
- Docker Desktop with Docker Compose, or a local PostgreSQL installation.

Render is not required for local development.

### Step 1 — Clone the Repository

```bash
git clone https://github.com/AkariRei/lost-found.git
cd lost-found
```

### Step 2 — Configure Environment Variables

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

Configure the values in the `.env` file.

| Variable | Description |
|---|---|
| `POSTGRES_USER` | PostgreSQL username |
| `POSTGRES_PASSWORD` | PostgreSQL password |
| `POSTGRES_DB` | Main application database |
| `POSTGRES_TEST_DB` | Separate testing database |
| `POSTGRES_PORT` | PostgreSQL port |
| `DATABASE_URL` | Main database connection URL |
| `TEST_DATABASE_URL` | Test database connection URL |
| `JWT_SECRET` | Secret used to sign JWT tokens |
| `ACCESS_TOKEN_MINUTES` | Access token expiration time |

Generate a secure JWT secret:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Replace the JWT secret placeholder with the generated value.

Ensure that the PostgreSQL username, password, port and database names match the corresponding database URLs.

Never commit the `.env` file or real credentials to the repository.

### Step 3 — Start PostgreSQL

```bash
docker compose up -d --wait postgres
```

Docker Compose starts PostgreSQL 17 and initializes the main and testing databases when a fresh database volume is created.

Alternatively, PostgreSQL can be installed and configured manually.

### Step 4 — Create a Virtual Environment

Windows:

```powershell
python -m venv .venv
```

Linux/macOS:

```bash
python3 -m venv .venv
```

### Step 5 — Install Dependencies

Windows:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

Linux/macOS:

```bash
.venv/bin/python -m pip install -r requirements-dev.txt
```

### Step 6 — Apply Database Migrations

Windows:

```powershell
.\.venv\Scripts\python.exe -m alembic upgrade head
```

Linux/macOS:

```bash
.venv/bin/python -m alembic upgrade head
```

### Step 7 — Add Demonstration Data (Optional)

Windows:

```powershell
.\.venv\Scripts\python.exe -m scripts.seed
```

Linux/macOS:

```bash
.venv/bin/python -m scripts.seed
```

The seed script prepares fictional demonstration data for development and project defence.

### Step 8 — Run the Application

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

## 8. Database Design

The application uses PostgreSQL with five relational database tables.

| Table | Description |
|---|---|
| `users` | Registered users, password hashes and roles |
| `items` | Lost and found announcements |
| `claims` | Requests submitted for announced items |
| `dropoff_points` | Campus drop-off locations |
| `reports` | Moderation reports submitted by users |

### Entity Relationship Diagram

```mermaid
erDiagram
    USERS ||--o{ ITEMS : publishes
    USERS ||--o{ CLAIMS : submits
    ITEMS ||--o{ CLAIMS : receives
    DROPOFF_POINTS |o--o{ ITEMS : associated_with
    USERS ||--o{ REPORTS : submits
    ITEMS |o--o{ REPORTS : receives
    USERS |o--o{ REPORTS : reviews

    USERS {
        int id PK
        string name
        string email UK
        string password_hash
        string role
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
        datetime hidden_at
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

    REPORTS {
        int id PK
        int item_id FK
        int reporter_id FK
        string reason
        text details
        string status
        int reviewed_by FK
        datetime reviewed_at
        datetime created_at
    }
```

### Database Relationships

- One user can publish multiple announcements.
- One user can submit multiple claims.
- One announcement can receive multiple claims.
- One drop-off point can be associated with multiple announcements.
- One user can submit multiple moderation reports.
- One announcement can receive multiple moderation reports.
- One administrator can review multiple reports.
- Deleting an announcement removes its associated claims.
- Moderation report history is preserved when the associated announcement is deleted.

### Database Constraints

The database uses foreign keys, check constraints, unique indexes and partial unique indexes to maintain data integrity.

These constraints help prevent:

- Duplicate user email addresses.
- Duplicate pending claims.
- Multiple accepted claims for the same item.
- Duplicate pending reports from the same user for the same item.
- Invalid roles and status values.

## 9. Database Migrations

Alembic is used to manage changes to the database schema.

The project contains three migrations.

| Migration | Purpose |
|---|---|
| `0001_campus.py` | Creates the initial users, items and claims tables |
| `0002_dropoff_points.py` | Adds the campus drop-off point directory |
| `0003_admin_moderation.py` | Adds user roles, listing visibility and moderation reports |

Apply all migrations:

```bash
python -m alembic upgrade head
```

Check the current migration:

```bash
python -m alembic current
```

View migration history:

```bash
python -m alembic history
```

## 10. API Documentation

The backend provides RESTful API endpoints for authentication, announcements, claims, drop-off points and moderation.

Interactive API documentation is available at:

http://127.0.0.1:8000/docs

Protected endpoints require a valid JWT access token.

```http
Authorization: Bearer <access_token>
```

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register` | Register a new user |
| POST | `/api/auth/login` | Authenticate and receive an access token |
| GET | `/api/auth/me` | Retrieve the authenticated user's information |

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
| GET | `/api/claims/mine` | Retrieve the current user's submitted claims |
| GET | `/api/items/{item_id}/claims` | Retrieve incoming claims |
| POST | `/api/items/{item_id}/claims` | Submit a claim |
| PATCH | `/api/items/{item_id}/claims/{claim_id}` | Accept or reject a claim |

### Moderation

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/items/{item_id}/reports` | Report an announcement |
| GET | `/api/admin/reports` | Retrieve moderation reports |
| GET | `/api/admin/activity` | Retrieve administrative statistics |
| PATCH | `/api/admin/reports/{report_id}` | Dismiss a report or hide an announcement |

Administrative endpoints require the administrator role.

### Supporting Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/dropoff-points` | Retrieve campus drop-off points |
| GET | `/api/health` | Check application and database availability |

### Search and Filtering

The announcement catalog supports the following query parameters:

| Parameter | Description |
|---|---|
| `q` | Search by title or description |
| `kind` | Filter lost or found announcements |
| `category` | Filter by item category |
| `location` | Filter by campus location |
| `status` | Filter by announcement status |
| `mine` | Retrieve the authenticated user's announcements |
| `skip` | Pagination offset |
| `limit` | Number of announcements returned |

The default page size is 12 announcements, with a maximum of 60.

Example:

```http
GET /api/items?kind=found&category=electronics&location=library&limit=12
```

## 11. Main Business Workflow

The main business workflow allows students to publish announcements and manage the return of belongings through claims.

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
    I --> J[Further claims prevented]
```

### Business Rules

1. Each announcement represents one item.
2. Only authenticated users can publish announcements.
3. Only the author can edit or delete their announcement.
4. Users cannot submit claims for their own announcements.
5. Users cannot submit duplicate pending claims for the same item.
6. Only the announcement author can accept or reject claims.
7. Only one claim can be accepted for each item.
8. Accepting a claim marks the item as returned.
9. Other pending claims are automatically rejected.
10. Returned items cannot receive additional claims.

### Announcement Statuses

| Status | Description |
|---|---|
| `open` | The announcement is active |
| `returned` | The item has been successfully returned |

### Claim Statuses

| Status | Description |
|---|---|
| `pending` | Waiting for the author's decision |
| `accepted` | Claim approved |
| `rejected` | Claim declined |

## 12. Administrative Moderation System

The moderation system is an additional feature designed to improve the safety and reliability of the platform.

Users can report announcements that contain inappropriate or suspicious content.

Administrators can review submitted reports, dismiss invalid reports or hide inappropriate announcements.

### User Roles

| Role | Permissions |
|---|---|
| Student | Publish announcements, submit claims, manage owned announcements and submit reports |
| Administrator | Access moderation reports, review reports, hide inappropriate announcements and view activity statistics |

Newly registered users receive the student role by default.

Administrator privileges cannot be assigned through the public registration form.

### Report Categories

| Category | Description |
|---|---|
| `spam` | Spam or irrelevant content |
| `inappropriate` | Inappropriate content |
| `personal_data` | Exposure of personal information |
| `other` | Other violations |

### Moderation Workflow

```mermaid
flowchart TD
    A[User reports announcement] --> B[Report is pending]
    B --> C[Administrator reviews report]
    C --> D{Administrator decision}
    D -->|Dismiss| E[Report dismissed]
    E --> F[Announcement remains visible]
    D -->|Hide| G[Announcement hidden]
    G --> H[Pending reports for item resolved]
    H --> I[Announcement removed from public catalog]
```

### Report Statuses

| Status | Description |
|---|---|
| `pending` | Waiting for administrator review |
| `dismissed` | Report reviewed and dismissed |
| `hidden` | Report resolved by hiding the announcement |

### Moderation Business Rules

- Only authenticated users can submit reports.
- Duplicate pending reports from the same user for the same item are prevented.
- Only administrators can review reports.
- Reviewed reports cannot be processed again.
- Hiding an announcement removes it from public access.
- Hiding an announcement resolves its other pending reports.
- Dismissing a report keeps the announcement visible.
- Moderation history is preserved when an announcement is deleted.

### Administrative Dashboard

The administrative dashboard displays statistics calculated from PostgreSQL:

- Total registered users.
- Announcements created during the last seven days.
- Number of pending moderation reports.
- Number of hidden announcements.

These statistics are calculated dynamically using SQLAlchemy queries rather than hardcoded values.

### Creating a Local Administrator

First, register an ordinary account through the application.

Then run:

```bash
python -m scripts.set_admin your-email@example.com
```

This command updates the existing account's role in the configured PostgreSQL database.

The administrator role is verified by the backend.

## 13. Authentication and Security

### Password Hashing

Passwords are hashed using Argon2id before being stored in PostgreSQL.

Plaintext passwords are not stored in the database.

### JWT Authentication

After successful login, the backend generates a JWT access token.

The frontend includes this token in authenticated HTTP requests.

The backend verifies the token before granting access to protected endpoints.

Frontend logout removes the stored authentication token.

### Authentication vs Authorization

Authentication determines who the user is.

Authorization determines which operations the authenticated user is allowed to perform.

The application uses both mechanisms to protect announcements, claims and administrative operations.

### Ownership Checks

Ownership checks are performed on the backend.

The backend compares the authenticated user's ID with the announcement author's ID before allowing protected modifications.

User IDs supplied by the frontend are not trusted as proof of ownership.

### Role-Based Access Control

Administrative endpoints use an administrator authentication dependency.

The backend checks the user's role stored in PostgreSQL before granting access to moderation functionality.

This prevents ordinary users from accessing administrator-only operations.

### Input Validation

Pydantic v2 validates incoming request data, including:

- Email addresses.
- Required fields.
- String lengths.
- Item categories.
- Campus locations.
- Claim decisions.
- Report reasons.
- Moderation decisions.
- Unexpected request fields.

### Safe Data Rendering

User-generated content is rendered safely using JavaScript DOM operations such as `textContent`.

This reduces the risk of cross-site scripting through announcement and claim content.

### Environment Security

Database credentials and JWT secrets are configured through environment variables.

The repository contains `.env.example` as a configuration template.

Real credentials and secrets must not be committed to Git.

## 14. Concurrency and Data Consistency

Multiple users may interact with the same announcement simultaneously.

Without concurrency protection, competing requests could cause multiple claims to be accepted for one item.

The application prevents this using PostgreSQL transactions, row-level locking and database constraints.

SQLAlchemy uses `SELECT FOR UPDATE` to lock relevant records while processing claim decisions.

When a claim is accepted:

1. The relevant item is locked.
2. The backend verifies ownership and the current item status.
3. The selected claim is marked as accepted.
4. The announcement is marked as returned.
5. Other pending claims are marked as rejected.
6. The transaction is committed.

If another request attempts to accept a competing claim, it must wait for the first transaction to finish.

The second request then checks the updated database state and is rejected if the item has already been returned.

Partial unique indexes provide additional protection against duplicate pending claims and multiple accepted claims.

Similar locking and duplicate checks are used in the moderation workflow.

## 15. Frontend Features

The frontend is implemented using HTML, CSS and vanilla JavaScript without additional frontend frameworks.

### Responsive Design

The interface adapts to desktop and mobile screen sizes.

### Multilingual Support

The application supports three languages:

- English.
- Kazakh.
- Russian.

Translations are managed in `i18n.js`.

The selected language is saved locally.

### Theme Management

The application supports light and dark themes.

The selected theme is preserved between browser sessions.

### Search and Pagination

Search requests use a 250 ms debounce to reduce unnecessary API requests while users are typing.

Server-side pagination limits the number of records retrieved from PostgreSQL in a single request.

### Personal Dashboard

Authenticated users can manage their announcements and review submitted and incoming claims.

### User Feedback

The interface provides feedback for different application states:

- Loading states.
- Successful operations.
- Empty search results.
- Validation errors.
- Failed HTTP requests.
- Unauthorized operations.

### Persistent Data

Announcements, claims, user accounts and reports are stored in PostgreSQL.

Browser storage is used for authentication tokens and interface preferences, not as a replacement for the database.

## 16. Error Handling

The application uses standard HTTP status codes to communicate request results.

| Status Code | Meaning |
|---|---|
| 200 | Successful request |
| 201 | Resource successfully created |
| 204 | Successful request without response content |
| 401 | Authentication required or invalid |
| 403 | Access forbidden |
| 404 | Resource not found |
| 409 | Business rule or resource conflict |
| 422 | Request validation failed |
| 503 | Database or service unavailable |

The frontend checks HTTP response statuses and displays useful error messages.

Internal database errors and stack traces are not intentionally exposed to users.

## 17. Automated Testing

The project contains 14 automated backend test functions implemented using pytest and FastAPI TestClient.

Tests use a separate PostgreSQL database configured through `TEST_DATABASE_URL`.

The testing configuration creates an isolated temporary database schema, applies migrations and cleans up test data.

### Test Coverage

| No. | Test |
|---|---|
| 1 | Registration, password hashing and duplicate email rejection |
| 2 | Login and JWT verification |
| 3 | Authentication requirements for protected endpoints |
| 4 | Announcement CRUD and filtering |
| 5 | Drop-off directory and found-item details |
| 6 | Invalid drop-off point associations |
| 7 | Unauthorized modification and claim access rejection |
| 8 | Invalid input and forged ownership rejection |
| 9 | Claim acceptance and automatic rejection of competing claims |
| 10 | Claim rejection and item-specific claim validation |
| 11 | Concurrent claim acceptance with only one successful claim |
| 12 | Administrator role enforcement |
| 13 | Hiding reported announcements and preventing public access |
| 14 | Report dismissal and moderation history preservation |

### Running Tests

Ensure that PostgreSQL is running and that `TEST_DATABASE_URL` points to a separate testing database.

Windows:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Linux/macOS:

```bash
.venv/bin/python -m pytest -q
```

For more detailed test output:

```bash
python -m pytest -v
```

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
- [ ] Submit a moderation report.
- [ ] Verify that ordinary users cannot access admin endpoints.
- [ ] Review a report using an administrator account.
- [ ] Hide an inappropriate announcement.
- [ ] Verify that hidden announcements are not publicly accessible.
- [ ] Verify persistence after browser reload.
- [ ] Verify persistence after backend restart.
- [ ] Test language switching.
- [ ] Test light and dark themes.
- [ ] Test desktop and mobile layouts.

## 18. Optional Cloud Deployment — Render

The repository includes a `render.yaml` configuration file for optional cloud deployment.

Render is a hosting platform that allows the FastAPI application and PostgreSQL database to run on remote servers.

Render does not replace FastAPI, PostgreSQL, SQLAlchemy or any other required technology.

The application can run locally without Render.

### Deployment Architecture

```mermaid
flowchart LR
    A[User Browser] -->|HTTPS| B[Render Web Service]
    B --> C[FastAPI Application]
    C --> D[(Render PostgreSQL)]
```

### Deployment Configuration

The `render.yaml` file defines:

- A Python web service.
- A PostgreSQL 17 database.
- Dependency installation.
- Application startup commands.
- Database migrations.
- Administrator initialization.
- Environment variables.
- Application health checks.

### Build Command

```bash
python -m pip install -r requirements.txt
```

This command installs the required production dependencies.

### Startup Command

```bash
python -m alembic upgrade head && python -m scripts.bootstrap_admin && exec python -m uvicorn app.main:app --host 0.0.0.0 --port "$PORT"
```

The startup command performs three operations:

1. Applies database migrations.
2. Initializes the deployment administrator.
3. Starts the FastAPI application using Uvicorn.

### Deployment Environment Variables

| Variable | Purpose |
|---|---|
| `DATABASE_URL` | Connection to the hosted PostgreSQL database |
| `JWT_SECRET` | Secure JWT signing secret |
| `CAMPUS_ADMIN_EMAIL` | Initial administrator email |
| `CAMPUS_ADMIN_PASSWORD` | Initial administrator password |
| `PORT` | Port assigned by the hosting platform |

The administrator initialization script requires a valid password containing at least 24 characters.

Deployment secrets are configured through the hosting environment rather than committed to the repository.

### Health Check

```http
GET /api/health
```

Render uses this endpoint to check application and database availability.

### Deployment Status

The repository contains the configuration required for Render deployment.

A public deployment URL can be added here after successful deployment and verification.

## 19. Demonstration Plan

The project defence demonstrates the complete application workflow using at least two user accounts and an administrator account.

### Scenario 1 — Announcement Management

1. Register or log in as a student.
2. Publish a found-item announcement.
3. View the announcement in the public catalog.
4. Search and filter announcements.
5. Edit the announcement.
6. Refresh the browser to demonstrate database persistence.

### Scenario 2 — Item Claim Workflow

1. Log in using another student account.
2. Open the announcement.
3. Submit a claim.
4. Return to the announcement author's account.
5. Review and accept the claim.
6. Verify that the item is marked as returned.
7. Demonstrate that additional claims are prevented.

### Scenario 3 — Administrative Moderation

1. Report an inappropriate demonstration announcement.
2. Log in using an administrator account.
3. Open the moderation dashboard.
4. Review the submitted report.
5. Hide the reported announcement.
6. Verify that it is no longer publicly accessible.

### Scenario 4 — Security and Testing

1. Attempt to modify another user's announcement.
2. Verify that the backend rejects the request.
3. Attempt to access an administrator endpoint as an ordinary user.
4. Demonstrate automated backend tests.

### Collaboration

Git is used for version control and collaborative development.

Individual contributions should be supported by meaningful commits, branches and pull or merge requests.

Every team member is responsible for understanding the complete application workflow and explaining their own contribution during the project defence.

## 20. AI-use Statement

AI tools were used to assist with the development and documentation of this project.

OpenAI Codex provided substantial assistance with:

- Initial project architecture.
- HTML, CSS and JavaScript implementation.
- FastAPI endpoints and backend services.
- PostgreSQL database models.
- SQLAlchemy implementation.
- Alembic migrations.
- Automated backend tests.
- Project submission materials.

ImageGen was used to generate the homepage hero illustration.

ChatGPT assisted with preparing and updating the English README based on the existing repository contents.

Team members are responsible for reviewing, understanding, testing and explaining the submitted code.

Individual contributions and verification results are documented separately in the contribution table.

## 21. Future Improvements

Possible future extensions include:

- Automatic matching of lost and found announcements.
- In-app notifications.
- Ownership verification questions.
- Saved announcements.
- Item activity history.
- Public campus recovery statistics.
- Advanced search and matching algorithms.

These features are proposed improvements and are not part of the current implementation.

## 22. Documentation

Additional project documentation:

- [Entity Relationship Diagram](submission/ERD.md)
- [Team Contributions and AI-use Statement](submission/CONTRIBUTIONS.md)
- [Defence Presentation](output/pdf/campus-lost-and-found-defence.pdf)
- [Interactive API Documentation](http://127.0.0.1:8000/docs)

## 23. Acknowledgements

[Just Lost & Found](https://www.justlostandfound.com/) was used as a reference for the catalog and help-section structure.

## 24. License

See the [LICENSE](LICENSE) file for licensing information.

---

**Campus Lost & Found**

CSS 225 — Web Programming Fundamentals

Final Project — Topic 1
