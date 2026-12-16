from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from sqlalchemy.exc import DataError, OperationalError

from app.database import DB
from app.errors import ApiError
from app.routers import auth, claims, dropoffs, items, reports

frontend = Path(__file__).resolve().parents[1] / "frontend"
app = FastAPI(title="Campus Lost & Found", version="1.0.0")

app.include_router(auth.router, prefix="/api")
app.include_router(items.router, prefix="/api")
app.include_router(claims.router, prefix="/api")
app.include_router(dropoffs.router, prefix="/api")
app.include_router(reports.router, prefix="/api")
app.mount("/assets", StaticFiles(directory=frontend / "assets"), name="assets")


@app.exception_handler(RequestValidationError)
def invalid_request(request: Request, exc: RequestValidationError):
    errors = []
    for issue in exc.errors():
        error = {"loc": issue["loc"], "type": issue["type"]}
        limits = {key: value for key, value in issue.get("ctx", {}).items() if key in {"min_length", "max_length"}}
        if limits:
            error["ctx"] = limits
        errors.append(error)
    return JSONResponse(status_code=422, content={"detail": errors})


@app.exception_handler(ApiError)
def api_error(request: Request, exc: ApiError):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "code": exc.code},
        headers=exc.headers,
    )


@app.exception_handler(OperationalError)
def database_unavailable(request: Request, exc: OperationalError):
    return JSONResponse(
        status_code=503,
        content={"detail": "Дерекқорға қосылу мүмкін болмады.", "code": "database_unavailable"},
    )

@app.exception_handler(DataError)
def invalid_data(request: Request, exc: DataError):
    return JSONResponse(
        status_code=422,
        content={"detail": "Деректер жарамсыз.", "code": "invalid_field"},
    )

@app.get("/api/health", tags=["Health"])
def health(db: DB):
    db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "postgresql"}


@app.get("/", include_in_schema=False)
def index():
    return FileResponse(frontend / "index.html")
