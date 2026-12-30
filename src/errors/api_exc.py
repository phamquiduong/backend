from fastapi import HTTPException


class APIException(HTTPException):
    app: str = "UNKNOWN"

    def __init__(
        self,
        status: int,
        code: str,
        msg: str,
        headers: dict[str, str] | None = None,
        fields: dict[str, str] | None = None,
    ) -> None:
        super().__init__(status_code=status, detail=msg, headers=headers)
        self.code = f"{self.app}-{self.status_code}-{code}"
        self.fields = fields

    def __str__(self) -> str:
        return f"{self.code}: {self.detail}"
