import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, PieChart, Pie, Cell, LineChart, Line, ResponsiveContainer, AreaChart, Area, RadialBarChart, RadialBar } from 'recharts';

const MetricsVisualization = ({ metrics }) => {
  const storageData = [
    { name: 'Original', size: metrics.plainSize, color: '#8884d8' },
    { name: 'Encrypted', size: metrics.encSize, color: '#82ca9d' },
    { name: 'Index', size: metrics.indexSize, color: '#ffc658' }
  ];

  const performanceData = [
    { name: 'Search Time', time: metrics.searchTime || 0, unit: 'ms', color: '#8884d8' },
    { name: 'Decryption Time', time: metrics.decryptionTime || 0, unit: 'ms', color: '#82ca9d' },
    { name: 'Last Search', time: metrics.lastSearchTime || 0, unit: 'ms', color: '#ffc658' }
  ];

  const encryptionDistribution = [
    { name: 'Admin Level', value: metrics.adminEntries || 0, fill: '#ff7300' },
    { name: 'Operator Level', value: metrics.operatorEntries || 0, fill: '#00ff7f' }
  ];

  const systemOverview = [
    { metric: 'Total Entries', value: metrics.totalEntries || 0, max: 100 },
    { metric: 'Search Efficiency', value: Math.min(100, (1000 / (metrics.searchTime || 1))), max: 100 },
    { metric: 'Encryption Ratio', value: metrics.overhead ? (100 - parseFloat(metrics.overhead)) : 0, max: 100 }
  ];

  const securityData = [
    { name: 'Admin Access', value: metrics.adminEntries, color: '#ff7300' },
    { name: 'Operator Access', value: metrics.operatorEntries, color: '#00ff7f' }
  ];

  const COLORS = ['#8884d8', '#82ca9d', '#ffc658', '#ff7300', '#00ff7f'];

  return (
    <div className="metrics-visualization">
      <h2>📊 System Metrics & Visualization</h2>
      
      <div className="metrics-summary">
        <div className="metric-card">
          <h4>🔍 Search Performance</h4>
          <div className="metric-value">{metrics.searchTime?.toFixed(2) || '0.00'} ms</div>
          <div className="metric-label">Average Search Time</div>
        </div>
        
        <div className="metric-card">
          <h4>🔓 Decryption Speed</h4>
          <div className="metric-value">{metrics.decryptionTime?.toFixed(2) || '0.00'} ms</div>
          <div className="metric-label">Per Entry Decryption</div>
        </div>
        
        <div className="metric-card">
          <h4>💾 Storage Overhead</h4>
          <div className="metric-value">{metrics.overhead || '0'}%</div>
          <div className="metric-label">Encryption Overhead</div>
        </div>
        
        <div className="metric-card">
          <h4>📚 Index Size</h4>
          <div className="metric-value">{(metrics.indexSize / 1024)?.toFixed(2) || '0.00'} KB</div>
          <div className="metric-label">Search Index</div>
        </div>
        
        {metrics.lastSearchTime && (
          <div className="metric-card">
            <h4>⚡ Last Search</h4>
            <div className="metric-value">{metrics.lastSearchTime.toFixed(2)} ms</div>
            <div className="metric-label">{metrics.lastSearchResults || 0} Results</div>
          </div>
        )}
      </div>

      <div className="charts-grid">
        <div className="chart-container">
          <h3>Storage Analysis</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={storageData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip formatter={(value) => [`${value} bytes`, 'Size']} />
              <Legend />
              <Bar dataKey="size" fill="#8884d8" />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-container">
          <h3>Performance Metrics</h3>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={performanceData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip formatter={(value) => [`${value} ms`, 'Time']} />
              <Legend />
              <Line type="monotone" dataKey="time" stroke="#82ca9d" strokeWidth={3} />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-container">
          <h3>Access Control Distribution</h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={encryptionDistribution}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, value }) => `${name}: ${value}`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {encryptionDistribution.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.fill} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-container">
          <h3>System Performance Overview</h3>
          <ResponsiveContainer width="100%" height={300}>
            <RadialBarChart cx="50%" cy="50%" innerRadius="20%" outerRadius="90%" data={systemOverview}>
              <RadialBar minAngle={15} label={{ position: 'insideStart', fill: '#fff' }} background clockWise dataKey="value" />
              <Legend iconSize={18} layout="vertical" verticalAlign="middle" align="right" />
              <Tooltip />
            </RadialBarChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-container">
          <h3>Storage Efficiency Trend</h3>
          <ResponsiveContainer width="100%" height={300}>
            <AreaChart data={storageData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip formatter={(value) => [`${value} bytes`, 'Size']} />
              <Area type="monotone" dataKey="size" stroke="#8884d8" fill="#8884d8" fillOpacity={0.6} />
            </AreaChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div className="detailed-metrics">
        <h3>Detailed Evaluation Report</h3>
        <div className="report-section">
          <h4>=== Evaluation Metrics ===</h4>
          <div className="report-line">[INFO] Search time: {metrics.searchTime?.toFixed(2) || '0.00'} ms</div>
          <div className="report-line">[INFO] Decryption time (per entry): {metrics.decryptionTime?.toFixed(2) || '0.00'} ms</div>
          <div className="report-line">[INFO] Storage overhead: {metrics.plainSize || 0} bytes plaintext → {metrics.encSize || 0} bytes encrypted</div>
          <div className="report-line">[INFO] Index size: {(metrics.indexSize / 1024)?.toFixed(2) || '0.00'} KB</div>
          <div className="report-line">[INFO] Total entries processed: {metrics.totalEntries || 0}</div>
          <div className="report-line">[INFO] Admin-level entries: {metrics.adminEntries || 0}</div>
          <div className="report-line">[INFO] Operator-level entries: {metrics.operatorEntries || 0}</div>
        </div>
      </div>
    </div>
  );
};

export default MetricsVisualization;