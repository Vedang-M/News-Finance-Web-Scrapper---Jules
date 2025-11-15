from fastapi import APIRouter
from app.data.seed import DEFAULT_TICKERS

router = APIRouter()

@router.get("/tickers")
def read_tickers():
    # In a real application, you might fetch this from a dedicated table
    # and join with aggregated data for summary stats.
    return {"tickers": DEFAULT_TICKERS}
