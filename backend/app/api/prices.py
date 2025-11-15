from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.data.database import get_db
from app.models import Price
from app.schemas import Price as PriceSchema

router = APIRouter()

@router.get("/prices/history", response_model=List[PriceSchema])
def read_price_history(
    db: Session = Depends(get_db),
    ticker: str = Query(...),
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None)
):
    query = db.query(Price).filter(Price.ticker == ticker)

    if start_date:
        query = query.filter(Price.date >= start_date)
    if end_date:
        query = query.filter(Price.date <= end_date)

    prices = query.order_by(Price.date).all()
    return prices
