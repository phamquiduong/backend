from pydantic import BaseModel

from fields.password import PasswordField
from fields.username import UsernameField


class LoginWithPassword(BaseModel):
    username: UsernameField
    password: PasswordField
