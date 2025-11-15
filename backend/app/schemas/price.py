from pydantic import BaseModel
from datetime import datetime

class PriceBase(BaseModel):
    ticker: str
    date: datetime
    open: float
    high: float
    low: float
    close: float
    volume: int

class PriceCreate(PriceBase):
    pass

class Price(PriceBase):
    id: int

    class Config:
        from_attributes = True
