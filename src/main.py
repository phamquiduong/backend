from fastapi import FastAPI

from apps.user.router import router as user_router

app = FastAPI()

# Include router
app.include_router(user_router)
