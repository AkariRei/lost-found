from fastapi import HTTPException


class ApiError(HTTPException):
    """Pair the existing human-readable detail with a stable translation key."""

    def __init__(self, status_code: int, code: str, detail: str, *, headers: dict[str, str] | None = None):
        super().__init__(status_code, detail=detail, headers=headers)
        self.code = code
