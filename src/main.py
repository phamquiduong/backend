from fastapi import FastAPI

from apps.auth import auth_router
from apps.user import user_router

app = FastAPI()

# Include router
app.include_router(user_router)
app.include_router(auth_router)
