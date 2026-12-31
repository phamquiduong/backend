from fastapi import FastAPI

from apps.auth import auth_router
from apps.base import base_router
from apps.user import user_router
from errors.handler import handle_error

app = FastAPI()

handle_error(app)

# Include router
app.include_router(base_router)
app.include_router(user_router)
app.include_router(auth_router)
