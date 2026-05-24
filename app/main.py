from fastapi import FastAPI

from app.api.routes.articles import router as articles_router

app = FastAPI(title="Mini Headless CMS")
app.include_router(articles_router)


@app.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}

