from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.data.database import Base
import datetime

class ArticleSentiment(Base):
    __tablename__ = "article_sentiment"

    id = Column(Integer, primary_key=True, index=True)
    article_id = Column(Integer, ForeignKey("articles.id"))
    sentiment_label = Column(String)
    sentiment_score = Column(Float)
    model_name = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    article = relationship("Article")
