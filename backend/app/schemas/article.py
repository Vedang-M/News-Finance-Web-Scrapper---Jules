from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class ArticleBase(BaseModel):
    url: str
    title: str
    summary: Optional[str] = None
    published_at: Optional[datetime] = None
    tickers: Optional[List[str]] = []

class ArticleCreate(ArticleBase):
    pass

class Article(ArticleBase):
    id: int
    source_id: int

    class Config:
        from_attributes = True
