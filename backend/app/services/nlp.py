from transformers import pipeline
import torch

# Load the sentiment analysis model
# Using a smaller, distilled model for efficiency
# In a production environment, you might use a larger, more accurate model
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english",
    # You can also use a finance-specific model like "ProsusAI/finbert"
    # model="ProsusAI/finbert",
    # but that would require more memory and compute.
    device=0 if torch.cuda.is_available() else -1 # Use GPU if available
)

def analyze_sentiment(text: str):
    """
    Analyzes the sentiment of a given text.
    """
    if not text:
        return {"label": "NEUTRAL", "score": 0.0}

    # Truncate text to fit model's max input size
    max_length = 512
    truncated_text = text[:max_length]

    try:
        results = sentiment_pipeline(truncated_text)
        return results[0]
    except Exception as e:
        print(f"Error during sentiment analysis: {e}")
        return {"label": "NEUTRAL", "score": 0.0}

if __name__ == "__main__":
    sample_text = "The stock market is expected to perform well in the coming months."
    sentiment = analyze_sentiment(sample_text)
    print(f"Text: '{sample_text}'")
    print(f"Sentiment: {sentiment}")
