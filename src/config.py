import os
from datetime import timedelta

from sqlalchemy import URL

# Database
DB_HOST = os.environ["DB_HOST"]
DB_PORT = int(os.environ["DB_PORT"])
DB_USER = os.environ["DB_USER"]
DB_PASS = os.environ["DB_PASS"]
DB_NAME = os.environ["DB_NAME"]
DB_URL = URL.create(
    drivername="postgresql+psycopg", username=DB_USER, password=DB_PASS, host=DB_HOST, port=DB_PORT, database=DB_NAME
)

# Redis
REDIS_URL = os.environ["REDIS_URL"]

# JWT
SECRET_KEY = os.environ["SECRET_KEY"]
ALGORITHM = "HS256"
ACCESS_EXP = timedelta(minutes=15)
REFRESH_EXP = timedelta(days=7)
