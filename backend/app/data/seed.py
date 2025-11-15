import asyncio
from sqlalchemy.orm import Session
from app.data.database import SessionLocal
from app.models.source import Source

# Define default sources and tickers
DEFAULT_SOURCES = [
    {"name": "CNBC", "base_url": "https://www.cnbc.com", "rss_url": "https://www.cnbc.com/id/100003114/device/rss/rss.html", "type": "newspaper"},
    {"name": "Reuters", "base_url": "https://www.reuters.com", "rss_url": "http://feeds.reuters.com/reuters/businessNews", "type": "newspaper"},
    {"name": "Yahoo Finance", "base_url": "https://finance.yahoo.com", "rss_url": "https://finance.yahoo.com/rss/topstories", "type": "blog"},
]

DEFAULT_TICKERS = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA", "NVDA", "JPM", "V", "JNJ", "WMT"]

def seed_data():
    db: Session = SessionLocal()
    try:
        # Seed sources
        for source_data in DEFAULT_SOURCES:
            source = db.query(Source).filter_by(name=source_data["name"]).first()
            if not source:
                db.add(Source(**source_data))
        db.commit()
        print("Sources seeded successfully.")

    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
