# FastAPI Copier Template

A small [Copier](https://copier.readthedocs.io/) template for starting a FastAPI
project with only the infrastructure you pick.

## What you get

- FastAPI with a `/health` endpoint and a test for it
- Typed settings with `pydantic-settings`
- Resources opened and closed in the app lifespan, exposed as dependencies
- uv, Ruff, pytest and a `justfile`
- Optional Dockerfile and Docker Compose setup
- Optional [Taskiq](https://taskiq-python.github.io/) background worker (needs a cache)

## Options

| Question | Choices | Default |
| --- | --- | --- |
| `project_name` | lowercase name, e.g. `my-api` | required |
| `project_description` | one line of text | `A FastAPI application` |
| `database` | `postgres`, `sqlite`, `none` (async SQLAlchemy) | `postgres` |
| `cache` | `none`, `valkey`, `redis` | `none` |
| `worker` | `true`, `false` (asked only when `cache` is not `none`) | `false` |
| `use_docker` | `true`, `false` | `true` |

## Usage

You need [uv](https://docs.astral.sh/uv/) and [just](https://just.systems/), plus
Docker if you choose the Docker setup.

```bash
uvx copier copy --trust gh:g0g0sama/fastapi_copier my-api
```

`--trust` is required because the template runs `uv sync` after copying. Read
[copier.yml](copier.yml) before trusting any template.

Then follow the next steps Copier prints.

To pull later template changes into a generated project (it must be a git
repository with a clean working tree):

```bash
uvx copier update --trust
```

## Not included in v1

Database migrations, authentication and CI.
