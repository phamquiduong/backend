from pydantic import BaseModel


class OneTimeResponse(BaseModel):
    token: str
