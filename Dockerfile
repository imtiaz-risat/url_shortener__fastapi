FROM python:3.14-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

COPY . .

RUN uv sync --frozen --no-cache --no-dev

CMD ["uv", "run", "fastapi", "run", "--host", "0.0.0.0", "--port", "8000"]