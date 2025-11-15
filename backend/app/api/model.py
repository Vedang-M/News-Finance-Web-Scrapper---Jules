from fastapi import APIRouter, Query
from app.services.ml_model import get_metrics, predict

router = APIRouter()

@router.get("/model/metrics")
def read_model_metrics():
    return get_metrics()

@router.get("/model/predict")
def predict_return(
    ticker: str = Query(...),
    date: str = Query(None) # In a real app, you might default to today
):
    # The date parameter is for consistency, though the predict function is a placeholder
    return predict(ticker, date)
