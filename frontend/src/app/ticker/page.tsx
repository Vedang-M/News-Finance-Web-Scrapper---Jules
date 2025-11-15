"use client";

import { useState, useEffect } from 'react';
import { fetchAggregatedSentiment, fetchTickers } from '@/lib/api';
import { BarChart, Bar, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042'];

export default function TickerExplorer() {
  const [tickers, setTickers] = useState<string[]>([]);
  const [selectedTicker, setSelectedTicker] = useState<string>('AAPL');
  const [sentimentData, setSentimentData] = useState<any[]>([]);
  const [sentimentDistribution, setSentimentDistribution] = useState<any[]>([]);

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
        const sentiment = await fetchAggregatedSentiment({ ticker: selectedTicker });
        setSentimentData(sentiment.map((s: any) => ({
          date: new Date(s.date).toLocaleDateString(),
          avg_sentiment: s.avg_sentiment,
          article_count: s.article_count,
        })));

        // Calculate sentiment distribution
        const pos = sentiment.reduce((acc: number, s: any) => acc + s.pos_share, 0);
        const neg = sentiment.reduce((acc: number, s: any) => acc + s.neg_share, 0);
        const neutral = sentiment.length - pos - neg;
        setSentimentDistribution([
          { name: 'Positive', value: pos },
          { name: 'Negative', value: neg },
          { name: 'Neutral', value: neutral },
        ]);
      }
      loadData();
    }
  }, [selectedTicker]);

  return (
    <div>
      <h1 className="text-3xl font-bold mb-4">Ticker Explorer</h1>
      <div className="mb-4">
        <select onChange={(e) => setSelectedTicker(e.target.value)} value={selectedTicker} className="p-2 border rounded">
          {tickers.map((ticker) => (
            <option key={ticker} value={ticker}>{ticker}</option>
          ))}
        </select>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div className="bg-white p-4 rounded shadow">
          <h2 className="text-xl font-bold mb-2">Sentiment Over Time</h2>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={sentimentData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Line type="monotone" dataKey="avg_sentiment" stroke="#8884d8" />
            </LineChart>
          </ResponsiveContainer>
        </div>
        <div className="bg-white p-4 rounded shadow">
          <h2 className="text-xl font-bold mb-2">Article Count Over Time</h2>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={sentimentData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Bar dataKey="article_count" fill="#82ca9d" />
            </BarChart>
          </ResponsiveContainer>
        </div>
        <div className="bg-white p-4 rounded shadow">
          <h2 className="text-xl font-bold mb-2">Sentiment Distribution</h2>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie data={sentimentDistribution} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={100} fill="#8884d8" label>
                {sentimentDistribution.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip />
              <Legend />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}
