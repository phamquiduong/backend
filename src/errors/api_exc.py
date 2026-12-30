from fastapi import HTTPException

from schemas.error import FieldError


class APIExc(HTTPException):
    def __init__(
        self,
        code: str,
        status: int,
        msg: str,
        headers: dict[str, str] | None = None,
        fields: list[FieldError] | None = None,
    ) -> None:
        super().__init__(status_code=status, detail=msg, headers=headers)
        self.code = code
        self.fields = fields

    def __str__(self) -> str:
        return f"<{self.status_code}-{self.code}-{self.detail}>"
