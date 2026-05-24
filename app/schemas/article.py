from pydantic import BaseModel, Field


class ArticleBase(BaseModel):
    title: str = Field(min_length=3, max_length=120)
    slug: str = Field(min_length=3, max_length=120)
    content: str = Field(min_length=1)
    published: bool = False


class ArticleCreate(ArticleBase):
    pass


class ArticleUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=120)
    slug: str | None = Field(default=None, min_length=3, max_length=120)
    content: str | None = Field(default=None, min_length=1)
    published: bool | None = None


class ArticleOut(ArticleBase):
    id: int

