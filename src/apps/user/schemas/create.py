from pydantic import BaseModel

from fields.password import PasswordField
from fields.username import UsernameField


class UserRegisterWithPassword(BaseModel):
    username: UsernameField
    password: PasswordField
