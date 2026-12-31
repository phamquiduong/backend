[![Testing](https://github.com/phamquiduong/backend/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/phamquiduong/backend/actions/workflows/test.yml)

> Run server
>
> ```bash
> docker compose up --build -d
> ```

<br>

> Migrate
>
> ```bash
> docker compose run --rm alembic upgrade head
> ```
>
> Downgrade
>
> ```bash
> docker compose run --rm alembic downgrade -1
> ```
