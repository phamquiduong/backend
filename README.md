[![Testing](https://github.com/phamquiduong/backend/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/phamquiduong/backend/actions/workflows/test.yml)
&nbsp;
[![DockerHub](https://github.com/phamquiduong/backend/actions/workflows/docker-hub.yml/badge.svg)](https://github.com/phamquiduong/backend/actions/workflows/docker-hub.yml)

<br>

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
