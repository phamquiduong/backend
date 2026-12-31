from fastapi import HTTPException


class APIExc(HTTPException):
    def __init__(
        self, status: int, msg: str, headers: dict[str, str] | None = None, fields: dict[str, str] | None = None
    ) -> None:
        super().__init__(status_code=status, detail=msg, headers=headers)
        self.fields = fields or {"__all__": msg}

    def __str__(self) -> str:
        return f"{self.status_code}: {self.detail}"
