from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import any_
from typing import List, Optional
from app.data.database import get_db
from app.models import Article
from app.schemas import Article as ArticleSchema

router = APIRouter()

@router.get("/articles", response_model=List[ArticleSchema])
def read_articles(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    ticker: Optional[str] = Query(None),
    source_id: Optional[int] = Query(None),
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None)
):
    query = db.query(Article)

    if ticker:
        query = query.filter(Article.tickers.cast(JSONB).contains([ticker]))
    if source_id:
        query = query.filter(Article.source_id == source_id)
    if start_date:
        query = query.filter(Article.published_at >= start_date)
    if end_date:
        query = query.filter(Article.published_at <= end_date)

    articles = query.offset(skip).limit(limit).all()
    return articles
