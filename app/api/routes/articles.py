from fastapi import APIRouter, HTTPException, status

from app.schemas.article import ArticleCreate, ArticleOut, ArticleUpdate

router = APIRouter(prefix="/articles", tags=["articles"])

# Stage 1: in-memory storage to focus on REST and structure first.
ARTICLES: dict[int, ArticleOut] = {}
NEXT_ID = 1


@router.get("/", response_model=list[ArticleOut])
def list_articles() -> list[ArticleOut]:
    return list(ARTICLES.values())


@router.get("/{article_id}", response_model=ArticleOut)
def get_article(article_id: int) -> ArticleOut:
    article = ARTICLES.get(article_id)
    if article is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Article not found")
    return article


@router.post("/", response_model=ArticleOut, status_code=status.HTTP_201_CREATED)
def create_article(payload: ArticleCreate) -> ArticleOut:
    global NEXT_ID

    article = ArticleOut(id=NEXT_ID, **payload.model_dump())
    ARTICLES[NEXT_ID] = article
    NEXT_ID += 1
    return article


@router.patch("/{article_id}", response_model=ArticleOut)
def update_article(article_id: int, payload: ArticleUpdate) -> ArticleOut:
    article = ARTICLES.get(article_id)
    if article is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Article not found")

    updated_data = article.model_dump()
    updated_data.update(payload.model_dump(exclude_unset=True))
    updated = ArticleOut(**updated_data)
    ARTICLES[article_id] = updated
    return updated


@router.delete("/{article_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_article(article_id: int) -> None:
    if article_id not in ARTICLES:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Article not found")
    del ARTICLES[article_id]

