"use client";

import { useState, useEffect } from 'react';
import { fetchPriceHistory, fetchAggregatedSentiment, fetchTickers } from '@/lib/api';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

export default function Overview() {
  const [tickers, setTickers] = useState<string[]>([]);
  const [selectedTicker, setSelectedTicker] = useState<string>('AAPL');
  const [priceData, setPriceData] = useState<any[]>([]);
  const [sentimentData, setSentimentData] = useState<any[]>([]);

  useEffect(() => {
    const loadTickers = async () => {
      const tickerData = await fetchTickers();
      setTickers(tickerData.tickers);
      setSelectedTicker(tickerData.tickers[0] || 'AAPL');
    }
    loadTickers();
  }, []);

  useEffect(() => {
    if (selectedTicker) {
      const loadData = async () => {
        const prices = await fetchPriceHistory(selectedTicker);
        const sentiment = await fetchAggregatedSentiment({ ticker: selectedTicker });

        // Combine data for charting
        const combinedData = prices.map((price: any) => {
          const matchingSentiment = sentiment.find((s: any) => new Date(s.date).toDateString() === new Date(price.date).toDateString());
          return {
            date: new Date(price.date).toLocaleDateString(),
            price: price.close,
            sentiment: matchingSentiment ? matchingSentiment.avg_sentiment : null,
          };
        });
        setPriceData(combinedData);
      }
      loadData();
    }
  }, [selectedTicker]);

  return (
    <div>
      <h1 className="text-3xl font-bold mb-4">Market Overview</h1>
      <div className="mb-4">
        <select onChange={(e) => setSelectedTicker(e.target.value)} value={selectedTicker} className="p-2 border rounded">
          {tickers.map((ticker) => (
            <option key={ticker} value={ticker}>{ticker}</option>
          ))}
        </select>
      </div>
      <div className="bg-white p-4 rounded shadow">
        <h2 className="text-xl font-bold mb-2">{selectedTicker} Price and Sentiment</h2>
        <ResponsiveContainer width="100%" height={400}>
          <LineChart data={priceData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="date" />
            <YAxis yAxisId="left" />
            <YAxis yAxisId="right" orientation="right" />
            <Tooltip />
            <Legend />
            <Line yAxisId="left" type="monotone" dataKey="price" stroke="#8884d8" />
            <Line yAxisId="right" type="monotone" dataKey="sentiment" stroke="#82ca9d" />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
