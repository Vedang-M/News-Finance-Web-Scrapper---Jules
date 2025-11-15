from pydantic import BaseModel
from datetime import datetime

class ArticleSentimentBase(BaseModel):
    sentiment_label: str
    sentiment_score: float
    model_name: str

class ArticleSentimentCreate(ArticleSentimentBase):
    article_id: int

class ArticleSentiment(ArticleSentimentBase):
    id: int
    article_id: int
    created_at: datetime

    class Config:
        from_attributes = True
