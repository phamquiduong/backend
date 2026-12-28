from pydantic import BaseModel

from fields import PasswordField, UsernameField


class UserCreateWithPassword(BaseModel):
    username: UsernameField
    password: PasswordField
