from fastapi import HTTPException

from schemas.error import FieldError


class APIException(HTTPException):
    app: str = "UNKNOWN"

    def __init__(
        self,
        status: int,
        code: str,
        msg: str,
        headers: dict[str, str] | None = None,
        fields: list[FieldError] | None = None,
    ) -> None:
        super().__init__(status_code=status, detail=msg, headers=headers)
        self.code = f"{self.app}_{self.status_code}_{code}"
        self.fields = fields

    def __str__(self) -> str:
        return f"<{self.status_code}-{self.code}-{self.detail}>"
