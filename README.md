# News + Finance Analytics Web App

This is a full-stack web application that scrapes financial news and market data, runs NLP and machine learning models on it, and provides a modern dashboard for visual analysis.

## Tech Stack

- **Backend:** Python 3.11, FastAPI, SQLAlchemy
- **Frontend:** Next.js (TypeScript), Tailwind CSS, Recharts
- **Database:** PostgreSQL
- **Scraping:** HTTPX, BeautifulSoup4, feedparser
- **Market Data:** yfinance
- **NLP/ML:** pandas, numpy, scikit-learn, transformers
- **Containerization:** Docker, Docker Compose

## How to Run Locally

### Prerequisites

- Docker
- Docker Compose

### Running with Docker

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Run the application:**
    ```bash
    make dev
    ```
    This will build the Docker images and start the backend, frontend, and database services.

3.  **Access the application:**
    -   Frontend: `http://localhost:3000`
    -   Backend API docs: `http://localhost:8000/docs`

### Database Migrations

To apply the latest database migrations, run:
```bash
make migrate
```

### Seeding the Database

To seed the database with initial sources and tickers, run:
```bash
make seed
```

## Example API Calls

-   **Get articles:** `GET http://localhost:8000/api/articles`
-   **Get tickers:** `GET http://localhost:8000/api/tickers`
-   **Get aggregated sentiment:** `GET http://localhost:8000/api/sentiment/aggregate?ticker=AAPL`

## Screenshots

(Placeholder for screenshots)
