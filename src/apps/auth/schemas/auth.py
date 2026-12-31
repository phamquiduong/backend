from datetime import datetime
from typing import Annotated

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel


class AuthResponse(BaseModel):
    access_token: str
    access_exp: datetime

    refresh_token: str
    refresh_exp: datetime


class OAuth2PasswordResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


OAuth2PasswordRequestFormDep = Annotated[OAuth2PasswordRequestForm, Depends()]

_oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login/token")
Oauth2SchemeDep = Annotated[str, Depends(_oauth2_scheme)]
