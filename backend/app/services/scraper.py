import httpx
import feedparser
from bs4 import BeautifulSoup
from datetime import datetime
import hashlib
from app.models.article import Article

async def scrape_source(source):
    if "rss" in source.type:
        return await scrape_rss(source)
    else:
        return await scrape_html(source)

async def scrape_rss(source):
    articles = []
    feed = feedparser.parse(source.rss_url)
    for entry in feed.entries:
        articles.append(await process_entry(entry, source))
    return articles

async def scrape_html(source):
    # This is a placeholder for a more complex HTML scraper
    # In a real-world scenario, you would use BeautifulSoup to find and extract article links
    # and then visit each link to extract the content.
    return []

async def process_entry(entry, source):
    # Extract data from RSS entry
    title = entry.title
    url = entry.link
    summary = entry.summary
    published_at = entry.get("published_parsed")
    if published_at:
        published_at = datetime(*published_at[:6])

    # Create a unique hash for the article
    hash_input = f"{source.id}{title}{url}".encode('utf-8')
    article_hash = hashlib.sha256(hash_input).hexdigest()

    # Placeholder for full text extraction
    full_text = await fetch_full_text(url)

    # Basic ticker detection (placeholder)
    tickers = detect_tickers(title + " " + summary)

    return Article(
        source_id=source.id,
        url=url,
        title=title,
        summary=summary,
        full_text=full_text,
        published_at=published_at,
        scraped_at=datetime.utcnow(),
        tickers=tickers,
        language='en', # Placeholder
        hash=article_hash
    )

async def fetch_full_text(url):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, follow_redirects=True, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            # This is highly dependent on the website's structure.
            # You would need to create specific selectors for each source.
            # For now, we'll just return the text of the body.
            if soup.body:
              return soup.body.get_text(separator=' ', strip=True)
            return ""
    except Exception as e:
        print(f"Error fetching full text for {url}: {e}")
        return ""

def detect_tickers(text):
    # This is a very basic ticker detection.
    # In a real-world scenario, you would use a more sophisticated method,
    # such as a pre-compiled list of tickers or a library like NLTK.
    words = text.split()
    tickers = [word.strip(".,") for word in words]
    tickers = [ticker for ticker in tickers if ticker.isupper() and len(ticker) > 1 and len(ticker) < 6 and ticker.isalpha()]
    return list(set(tickers))
