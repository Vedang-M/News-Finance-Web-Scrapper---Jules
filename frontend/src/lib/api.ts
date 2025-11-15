const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000/api";

export async function fetchArticles(params: any = {}) {
    const query = new URLSearchParams(params).toString();
    const response = await fetch(`${API_BASE_URL}/articles?${query}`);
    return response.json();
}

export async function fetchTickers() {
    const response = await fetch(`${API_BASE_URL}/tickers`);
    return response.json();
}

export async function fetchAggregatedSentiment(params: any = {}) {
    const query = new URLSearchParams(params).toString();
    const response = await fetch(`${API_BASE_URL}/sentiment/aggregate?${query}`);
    return response.json();
}

export async function fetchPriceHistory(ticker: string, params: any = {}) {
    const query = new URLSearchParams({ ticker, ...params }).toString();
    const response = await fetch(`${API_BASE_URL}/prices/history?${query}`);
    return response.json();
}

export async function fetchModelMetrics() {
    const response = await fetch(`${API_BASE_URL}/model/metrics`);
    return response.json();
}

export async function fetchModelPrediction(ticker: string, date?: string) {
    const params = { ticker, date: date || new Date().toISOString().split('T')[0] };
    const query = new URLSearchParams(params).toString();
    const response = await fetch(`${API_BASE_URL}/model/predict?${query}`);
    return response.json();
}
