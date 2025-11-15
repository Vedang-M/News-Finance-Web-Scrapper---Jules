from apscheduler.schedulers.asyncio import AsyncIOScheduler
from sqlalchemy.orm import Session
from app.data.database import SessionLocal
from app.models.source import Source
from app.models.article import Article
from app.models.article_sentiment import ArticleSentiment
from app.services.scraper import scrape_source
from app.services.market_data import update_price_data
from app.services.nlp import analyze_sentiment
from app.services.feature_engineering import run_feature_engineering
from app.services.ml_model import train_model
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def run_scraper():
    db: Session = SessionLocal()
    try:
        sources = db.query(Source).all()
        for source in sources:
            logger.info(f"Scraping source: {source.name}")
            new_articles_data = await scrape_source(source)

            saved_count = 0
            skipped_duplicates = 0
            for article_data in new_articles_data:
                existing_article = db.query(Article).filter_by(hash=article_data.hash).first()
                if not existing_article:
                    # Save article
                    db.add(article_data)
                    db.flush() # To get the article ID

                    # Analyze sentiment
                    text_to_analyze = f"{article_data.title}. {article_data.summary}"
                    sentiment_result = analyze_sentiment(text_to_analyze)

                    sentiment_entry = ArticleSentiment(
                        article_id=article_data.id,
                        sentiment_label=sentiment_result['label'],
                        sentiment_score=sentiment_result['score'],
                        model_name="distilbert-base-uncased-finetuned-sst-2-english"
                    )
                    db.add(sentiment_entry)
                    saved_count += 1
                else:
                    skipped_duplicates += 1
            db.commit()
            logger.info(f"Finished scraping {source.name}. Fetched: {len(new_articles_data)}, New: {saved_count}, Skipped Duplicates: {skipped_duplicates}")
    finally:
        db.close()

def run_market_data_update():
    logger.info("Updating market data...")
    update_price_data()
    logger.info("Market data update complete.")

def run_feature_engineering_job():
    logger.info("Running feature engineering...")
    run_feature_engineering()
    logger.info("Feature engineering complete.")

def run_model_training():
    logger.info("Training model...")
    train_model()
    logger.info("Model training complete.")

scheduler = AsyncIOScheduler()
scheduler.add_job(run_scraper, 'interval', minutes=30)
scheduler.add_job(run_market_data_update, 'interval', days=1)
scheduler.add_job(run_feature_engineering_job, 'interval', days=1)
scheduler.add_job(run_model_training, 'interval', days=7) # Retrain weekly
