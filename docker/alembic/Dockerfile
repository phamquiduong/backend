FROM python:3.15-slim

# Set environment variable to ensure Python output is not buffered
ENV PYTHONUNBUFFERED=1

# Copy uv binary from the uv image
RUN pip install alembic psycopg[binary]

# Copy source code
WORKDIR /migration
COPY /migration /migration

# Run the application using Gunicorn
ENTRYPOINT [ "alembic" ]
CMD [ "upgrade", "head" ]
