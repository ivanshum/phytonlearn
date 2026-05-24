# Mini Headless CMS (Python Learning Path)

Goal: build a small REST API first, then add GraphQL, then connect to Astro frontend.

## Stage 1 (current): API skeleton + CRUD

What we build now:
- `FastAPI` app
- `Article` model with validation
- CRUD endpoints (`GET/POST/PATCH/DELETE`)
- In-memory storage (simple and fast for learning)

Project structure:
- `app/main.py` - FastAPI app entrypoint
- `app/api/routes/articles.py` - route handlers
- `app/schemas/article.py` - input/output schemas (Pydantic)

Run:

```bash
uv run uvicorn app.main:app --reload
```

Open docs:
- Swagger UI: `http://127.0.0.1:8000/docs`
- Health: `http://127.0.0.1:8000/health`

## Stage 2 (next)

- Add SQLite + SQLAlchemy (or SQLModel)
- Move from in-memory dict to real DB
- Add migrations (`alembic`)

## Stage 3

- Add auth (JWT)
- Role model (`admin`, `editor`, `viewer`)

## Stage 4

- Add GraphQL endpoint
- Reuse same services as REST

## Stage 5

- Astro integration (fetch from REST/GraphQL)
- Draft/published content workflow
