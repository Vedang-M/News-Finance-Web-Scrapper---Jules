import pytest
from app.services.nlp import analyze_sentiment

def test_analyze_sentiment():
    positive_text = "The market is showing strong growth."
    sentiment = analyze_sentiment(positive_text)
    assert sentiment['label'] == 'POSITIVE'
    assert sentiment['score'] > 0.5

    negative_text = "There are concerns about a potential recession."
    sentiment = analyze_sentiment(negative_text)
    assert sentiment['label'] == 'NEGATIVE'
    assert sentiment['score'] > 0.5

    neutral_text = ""
    sentiment = analyze_sentiment(neutral_text)
    assert sentiment['label'] == 'NEUTRAL'
    assert sentiment['score'] == 0.0
