import pandas as pd
from sqlalchemy.orm import Session
from app.data.database import SessionLocal
from app.models import Article, ArticleSentiment, Price, TickerAggregates
from datetime import datetime, timedelta

def run_feature_engineering():
    db: Session = SessionLocal()
    try:
        # Get all articles with sentiment
        sentiments = pd.read_sql(db.query(ArticleSentiment).statement, db.bind)
        articles = pd.read_sql(db.query(Article).statement, db.bind)

        if sentiments.empty or articles.empty:
            print("No sentiment or article data to process.")
            return

        # Merge and process data
        df = pd.merge(sentiments, articles, left_on='article_id', right_on='id')
        df['date'] = pd.to_datetime(df['published_at']).dt.date

        # Explode tickers
        df = df.explode('tickers')
        df = df.rename(columns={'tickers': 'ticker'})

        # Aggregate sentiment by (ticker, date)
        agg_sentiment = df.groupby(['ticker', 'date']).agg(
            avg_sentiment=('sentiment_score', 'mean'),
            article_count=('id_x', 'count'),
            pos_share=('sentiment_label', lambda x: (x == 'POSITIVE').sum() / len(x)),
            neg_share=('sentiment_label', lambda x: (x == 'NEGATIVE').sum() / len(x))
        ).reset_index()

        # Get price data
        prices = pd.read_sql(db.query(Price).statement, db.bind)
        prices['date'] = pd.to_datetime(prices['date']).dt.date

        # Calculate forward returns
        prices['return_1d'] = prices.groupby('ticker')['close'].pct_change(1).shift(-1)
        prices['return_5d'] = prices.groupby('ticker')['close'].pct_change(5).shift(-5)

        # Merge sentiment with price data
        final_df = pd.merge(agg_sentiment, prices, on=['ticker', 'date'], how='left')

        # Save to ticker_aggregates
        final_df = final_df.dropna(subset=['return_1d'])
        for _, row in final_df.iterrows():
            # Check if record exists
            existing_record = db.query(TickerAggregates).filter_by(ticker=row['ticker'], date=row['date']).first()
            if not existing_record:
                agg_entry = TickerAggregates(
                    ticker=row['ticker'],
                    date=row['date'],
                    avg_sentiment=row['avg_sentiment'],
                    pos_share=row['pos_share'],
                    neg_share=row['neg_share'],
                    article_count=row['article_count'],
                    return_1d=row['return_1d'],
                    return_5d=row.get('return_5d')
                )
                db.add(agg_entry)
        db.commit()
        print("Feature engineering complete.")

    finally:
        db.close()

if __name__ == "__main__":
    run_feature_engineering()
