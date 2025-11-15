from pydantic import BaseModel
from datetime import datetime

class TickerAggregatesBase(BaseModel):
    ticker: str
    date: datetime
    avg_sentiment: float
    pos_share: float
    neg_share: float
    article_count: int
    return_1d: float
    return_5d: float

class TickerAggregatesCreate(TickerAggregatesBase):
    pass

class TickerAggregates(TickerAggregatesBase):
    id: int

    class Config:
        from_attributes = True
