import yfinance as yf
import pandas as pd
from sqlalchemy.orm import Session
from app.data.database import SessionLocal
from app.models.price import Price
from app.data.seed import DEFAULT_TICKERS
from datetime import datetime, timedelta

def get_all_tickers():
    # In a real application, you might have a separate table for tickers
    # or get them from another service. For now, we'll use the seed list.
    return DEFAULT_TICKERS

def update_price_data():
    db: Session = SessionLocal()
    try:
        tickers = get_all_tickers()
        for ticker in tickers:
            # Check for the latest entry
            latest_price = db.query(Price).filter_by(ticker=ticker).order_by(Price.date.desc()).first()

            start_date = latest_price.date + timedelta(days=1) if latest_price else datetime.now() - timedelta(days=2*365)

            if start_date < datetime.now():
                data = yf.download(ticker, start=start_date.strftime('%Y-%m-%d'), end=datetime.now().strftime('%Y-%m-%d'))

                if not data.empty:
                    for index, row in data.iterrows():
                        price_entry = Price(
                            ticker=ticker,
                            date=index,
                            open=row['Open'],
                            high=row['High'],
                            low=row['Low'],
                            close=row['Close'],
                            volume=row['Volume']
                        )
                        db.add(price_entry)
                    db.commit()
                    print(f"Updated price data for {ticker}")
    finally:
        db.close()

if __name__ == "__main__":
    update_price_data()
