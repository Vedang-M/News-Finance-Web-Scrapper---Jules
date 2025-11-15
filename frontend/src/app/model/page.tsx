"use client";

import { useState, useEffect } from 'react';
import { fetchModelMetrics } from '@/lib/api';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

export default function ModelInsights() {
  const [metrics, setMetrics] = useState<any>(null);

  useEffect(() => {
    async function loadMetrics() {
      const metricsData = await fetchModelMetrics();
      setMetrics(metricsData);
    }
    loadMetrics();
  }, []);

  return (
    <div>
      <h1 className="text-3xl font-bold mb-4">Model Insights</h1>
      {metrics ? (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="bg-white p-4 rounded shadow">
            <h2 className="text-xl font-bold mb-2">Performance Metrics</h2>
            <ul>
              <li><strong>Accuracy:</strong> {metrics.accuracy.toFixed(2)}</li>
              <li><strong>ROC AUC:</strong> {metrics.roc_auc.toFixed(2)}</li>
              <li><strong>Precision:</strong> {metrics.precision.toFixed(2)}</li>
              <li><strong>Recall:</strong> {metrics.recall.toFixed(2)}</li>
              <li><strong>F1 Score:</strong> {metrics.f1_score.toFixed(2)}</li>
            </ul>
          </div>
          <div className="bg-white p-4 rounded shadow">
            <h2 className="text-xl font-bold mb-2">Confusion Matrix</h2>
            <div className="flex justify-center">
              <table>
                <tbody>
                  <tr>
                    <td className="border p-2">{metrics.confusion_matrix[0][0]}</td>
                    <td className="border p-2">{metrics.confusion_matrix[0][1]}</td>
                  </tr>
                  <tr>
                    <td className="border p-2">{metrics.confusion_matrix[1][0]}</td>
                    <td className="border p-2">{metrics.confusion_matrix[1][1]}</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      ) : (
        <p>Loading model metrics...</p>
      )}
    </div>
  );
}
