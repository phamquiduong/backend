import os
from datetime import timedelta

from sqlalchemy import URL

# Database
_DB_DRIVER = "postgresql+psycopg"
_DB_HOST = os.environ["DB_HOST"]
_DB_PORT = int(os.environ["DB_PORT"])
_DB_USER = os.environ["DB_USER"]
_DB_PASS = os.environ["DB_PASS"]
_DB_NAME = os.environ["DB_NAME"]
DB_URL = URL.create(
    drivername=_DB_DRIVER, username=_DB_USER, password=_DB_PASS, host=_DB_HOST, port=_DB_PORT, database=_DB_NAME
)

# Redis
REDIS_URL = os.environ["REDIS_URL"]

# JWT
SECRET_KEY = os.environ["SECRET_KEY"]
ALGORITHM = "HS256"
ACCESS_EXP = timedelta(minutes=15)
REFRESH_EXP = timedelta(days=7)
