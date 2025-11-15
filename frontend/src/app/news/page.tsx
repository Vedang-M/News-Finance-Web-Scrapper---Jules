"use client";

import { useState, useEffect } from 'react';
import { fetchArticles } from '@/lib/api';

export default function NewsFeed() {
  const [articles, setArticles] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadArticles() {
      setLoading(true);
      const articleData = await fetchArticles();
      setArticles(articleData);
      setLoading(false);
    }
    loadArticles();
  }, []);

  return (
    <div>
      <h1 className="text-3xl font-bold mb-4">News Feed</h1>
      <div className="bg-white p-4 rounded shadow">
        {loading ? (
          <p>Loading articles...</p>
        ) : (
          <table className="w-full">
            <thead>
              <tr>
                <th className="text-left">Date</th>
                <th className="text-left">Title</th>
                <th className="text-left">Source</th>
                <th className="text-left">Tickers</th>
              </tr>
            </thead>
            <tbody>
              {articles.map((article) => (
                <tr key={article.id}>
                  <td>{new Date(article.published_at).toLocaleDateString()}</td>
                  <td><a href={article.url} target="_blank" rel="noopener noreferrer" className="text-blue-500 hover:underline">{article.title}</a></td>
                  <td>{article.source_id}</td>
                  <td>{article.tickers.join(', ')}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
