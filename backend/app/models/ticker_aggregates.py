from sqlalchemy import Column, Integer, String, Float, DateTime
from app.data.database import Base

class TickerAggregates(Base):
    __tablename__ = "ticker_aggregates"

    id = Column(Integer, primary_key=True, index=True)
    ticker = Column(String, index=True)
    date = Column(DateTime, index=True)
    avg_sentiment = Column(Float)
    pos_share = Column(Float)
    neg_share = Column(Float)
    article_count = Column(Integer)
    return_1d = Column(Float)
    return_5d = Column(Float)
