from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.core.scheduler import scheduler, run_scraper, run_market_data_update, run_feature_engineering_job, run_model_training
from app.api import articles, tickers, sentiment, prices, model

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Start the scheduler
    scheduler.start()
    # Run jobs once on startup
    await run_scraper()
    run_market_data_update()
    run_feature_engineering_job()
    run_model_training()
    yield
    # Shut down the scheduler
    scheduler.shutdown()

app = FastAPI(title="News + Finance Analytics", lifespan=lifespan)

app.include_router(articles.router, prefix="/api", tags=["articles"])
app.include_router(tickers.router, prefix="/api", tags=["tickers"])
app.include_router(sentiment.router, prefix="/api", tags=["sentiment"])
app.include_router(prices.router, prefix="/api", tags=["prices"])
app.include_router(model.router, prefix="/api", tags=["model"])


@app.get("/health")
def health_check():
    return {"status": "ok"}
