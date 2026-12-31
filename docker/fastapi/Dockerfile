FROM python:3.15-alpine

# Set environment variable to ensure Python output is not buffered
ENV PYTHONUNBUFFERED=1

# Copy uv binary from the uv image
COPY --from=docker.io/astral/uv:latest /uv /bin/uv

# Install Python package
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project --no-cache --no-build

# Copy source code
WORKDIR /src
COPY /src /src

# Expose the port that the FastAPI application will run on
EXPOSE 8000

# Run the application using Uvicorn
ENTRYPOINT [ "uv", "run", "--no-sync", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000" ]
