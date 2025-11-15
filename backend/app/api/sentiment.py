from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.data.database import get_db
from app.models import TickerAggregates
from app.schemas import TickerAggregates as TickerAggregatesSchema

router = APIRouter()

@router.get("/sentiment/aggregate", response_model=List[TickerAggregatesSchema])
def read_aggregated_sentiment(
    db: Session = Depends(get_db),
    ticker: Optional[str] = Query(None),
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None)
):
    query = db.query(TickerAggregates)

    if ticker:
        query = query.filter(TickerAggregates.ticker == ticker)
    if start_date:
        query = query.filter(TickerAggregates.date >= start_date)
    if end_date:
        query = query.filter(TickerAggregates.date <= end_date)

    aggregates = query.all()
    return aggregates
