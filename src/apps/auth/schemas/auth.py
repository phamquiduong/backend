from datetime import datetime

from pydantic import BaseModel


class AuthResponse(BaseModel):
    access_token: str
    access_exp: datetime

    refresh_token: str
    refresh_exp: datetime
