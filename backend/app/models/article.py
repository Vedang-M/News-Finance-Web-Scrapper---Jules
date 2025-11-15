from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey
from sqlalchemy.orm import relationship
from app.data.database import Base

class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    source_id = Column(Integer, ForeignKey("sources.id"))
    url = Column(String, unique=True, index=True)
    title = Column(String)
    summary = Column(String)
    full_text = Column(String)
    published_at = Column(DateTime)
    scraped_at = Column(DateTime)
    tickers = Column(JSON)
    language = Column(String)
    hash = Column(String, unique=True, index=True)

    source = relationship("Source")
