from pydantic import BaseModel, ConfigDict


class FieldError(BaseModel):
    name: str
    message: str


class ErrorResponse(BaseModel):
    status: int
    code: str
    message: str
    fields: list[FieldError] | None = None

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "status": 400,
                "code": "SYS_INVALID",
                "message": "Invalid",
                "fields": [{"name": "password", "message": "String should have at least 8 characters"}],
            },
        }
    )
