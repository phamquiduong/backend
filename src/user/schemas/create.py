from pydantic import BaseModel

from common.fields import PasswordField, UsernameField


class UserCreateWithPassword(BaseModel):
    username: UsernameField
    password: PasswordField
