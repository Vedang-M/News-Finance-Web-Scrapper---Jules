import pytest
from app.services.scraper import detect_tickers

def test_detect_tickers():
    text = "This is a test sentence about AAPL and GOOGL stocks."
    tickers = detect_tickers(text)
    assert "AAPL" in tickers
    assert "GOOGL" in tickers
    assert "TSLA" not in tickers

    text_with_punctuation = "Another test, with MSFT."
    tickers = detect_tickers(text_with_punctuation)
    assert "MSFT" in tickers

    text_no_tickers = "This sentence has no tickers."
    tickers = detect_tickers(text_no_tickers)
    assert len(tickers) == 0
