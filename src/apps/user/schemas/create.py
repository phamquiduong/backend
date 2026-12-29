from pydantic import BaseModel

from fields.password import PasswordField
from fields.username import UsernameField


class UserCreateWithPassword(BaseModel):
    username: UsernameField
    password: PasswordField
