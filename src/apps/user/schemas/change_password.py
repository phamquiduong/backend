from pydantic import BaseModel, model_validator


class ChangePassword(BaseModel):
    current_password: str
    new_password: str

    @model_validator(mode="after")
    def _validate_password(self):
        if self.current_password == self.new_password:
            raise ValueError("New password must be different from current password")

        return self
