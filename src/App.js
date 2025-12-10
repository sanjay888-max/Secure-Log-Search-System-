import React, { useState, useEffect } from 'react';
import { generateKey, encryptEntry, decryptEntry, generateSearchKey, generateTrapdoor } from './crypto';
import { User, determineEncKey, canDecrypt } from './rbac';
import { buildEncryptedIndex, searchIndex } from './sse';
import FileUpload from './FileUpload';
import MetricsVisualization from './MetricsVisualization';
import './App.css';

function App() {
  const [keys, setKeys] = useState({});
  const [searchKey, setSearchKey] = useState('');
  const [encryptedEntries, setEncryptedEntries] = useState([]);
  const [index, setIndex] = useState({});
  const [role, setRole] = useState('admin');
  const [keyword, setKeyword] = useState('');
  const [results, setResults] = useState([]);
  const [metrics, setMetrics] = useState({});
  const [isInitialized, setIsInitialized] = useState(false);
  const [uploadedLogs, setUploadedLogs] = useState([]);
  const [fileName, setFileName] = useState('');
  const [processingTime, setProcessingTime] = useState({});

  useEffect(() => {
    initializeKeys();
  }, []);

  const initializeKeys = () => {
    const keysDict = {
      key_admin: generateKey(),
      key_operator: generateKey()
    };
    const sKey = generateSearchKey();
    
    setKeys(keysDict);
    setSearchKey(sKey);
    setIsInitialized(true);
    console.log('Keys initialized');
  };

  const processLogs = (logs, filename) => {
    const startTime = performance.now();
    
    console.log(`Processing ${logs.length} log entries from ${filename}...`);
    
    // Encrypt logs
    const encrypted = [];
    const encKeyIds = [];
    let adminCount = 0;
    let operatorCount = 0;
    
    logs.forEach((entry, idx) => {
      const encKeyId = determineEncKey(entry);
      const ciphertext = encryptEntry(entry, keys[encKeyId]);
      encrypted.push({ id: idx, ciphertext, encKeyId });
      encKeyIds.push(encKeyId);
      
      if (encKeyId === 'key_admin') adminCount++;
      else operatorCount++;
    });
    
    // Build search index
    const searchIndexResult = buildEncryptedIndex(logs, searchKey, encKeyIds);
    
    const processingEndTime = performance.now();
    const totalProcessingTime = processingEndTime - startTime;
    
    setUploadedLogs(logs);
    setFileName(filename);
    setEncryptedEntries(encrypted);
    setIndex(searchIndexResult);
    
    // Calculate comprehensive metrics
    const plainSize = logs.join('').length;
    const encSize = encrypted.reduce((sum, entry) => sum + entry.ciphertext.length, 0);
    
    // Measure search performance
    const searchStart = performance.now();
    const testTrapdoor = generateTrapdoor('test', searchKey);
    searchIndex(testTrapdoor, searchIndexResult);
    const searchEnd = performance.now();
    const searchTime = searchEnd - searchStart;
    
    // Measure decryption performance
    const decryptStart = performance.now();
    if (encrypted.length > 0) {
      decryptEntry(encrypted[0].ciphertext, keys[encrypted[0].encKeyId]);
    }
    const decryptEnd = performance.now();
    const decryptionTime = decryptEnd - decryptStart;
    
    const metricsData = {
      plainSize,
      encSize,
      overhead: ((encSize - plainSize) / plainSize * 100).toFixed(1),
      indexSize: JSON.stringify(searchIndexResult).length,
      searchTime,
      decryptionTime,
      totalEntries: logs.length,
      adminEntries: adminCount,
      operatorEntries: operatorCount,
      processingTime: totalProcessingTime
    };
    
    setMetrics(metricsData);
    setProcessingTime({ total: totalProcessingTime });
    
    console.log('Processing completed:', metricsData);
  };

  const handleSearch = () => {
    if (!keyword.trim()) return;
    
    const searchStart = performance.now();
    const user = new User(role, keys);
    const trapdoor = generateTrapdoor(keyword.toLowerCase(), searchKey);
    const matches = searchIndex(trapdoor, index);
    const searchEnd = performance.now();
    
    console.log(`[DEBUG] Found ${matches.length} matches for keyword '${keyword}'`);
    
    const decryptedResults = [];
    matches.forEach(match => {
      if (canDecrypt(user, match.encKeyId)) {
        const entry = encryptedEntries.find(e => e.id === match.entryId);
        if (entry) {
          const decrypted = decryptEntry(entry.ciphertext, user.keys[match.encKeyId]);
          if (decrypted && decrypted.toLowerCase().includes(keyword.toLowerCase())) {
            decryptedResults.push(decrypted);
          }
        }
      }
    });
    
    console.log('Decrypted exact matches:', decryptedResults.length > 0 ? decryptedResults : 'None');
    
    setResults(decryptedResults);
    
    // Update search metrics
    setMetrics(prev => ({
      ...prev,
      lastSearchTime: searchEnd - searchStart,
      lastSearchResults: decryptedResults.length
    }));
  };

  return (
    <div className="app">
      <header className="header">
        <h1>🔐 Secure Log System</h1>
        <p>Searchable Symmetric Encryption with Role-Based Access Control</p>
      </header>

      <div className="container">
        {!isInitialized ? (
          <div className="loading">Initializing system...</div>
        ) : (
          <>
            <div className="section">
              <FileUpload onFileProcessed={processLogs} userRole={role} />
            </div>

            {uploadedLogs.length > 0 && (
              <div className="section">
                <h2>📋 Processing Status</h2>
                <div className="status-grid">
                  <div className="status-item">
                    <span className="label">File Processed:</span>
                    <span className="value">{fileName}</span>
                  </div>
                  <div className="status-item">
                    <span className="label">Log Entries:</span>
                    <span className="value">{uploadedLogs.length}</span>
                  </div>
                  <div className="status-item">
                    <span className="label">Encrypted Entries:</span>
                    <span className="value">{encryptedEntries.length}</span>
                  </div>
                  <div className="status-item">
                    <span className="label">Index Keywords:</span>
                    <span className="value">{Object.keys(index).length}</span>
                  </div>
                  <div className="status-item">
                    <span className="label">Processing Time:</span>
                    <span className="value">{processingTime.total?.toFixed(2) || '0'} ms</span>
                  </div>
                </div>
              </div>
            )}

            <div className="section">
              <h2>Search Interface</h2>
              <div className="search-form">
                <div className="form-group">
                  <label>Role:</label>
                  <select value={role} onChange={(e) => setRole(e.target.value)}>
                    <option value="admin">Admin (Full Access)</option>
                    <option value="operator">Operator (Limited Access)</option>
                  </select>
                </div>
                <div className="form-group">
                  <label>Search Keyword:</label>
                  <input
                    type="text"
                    value={keyword}
                    onChange={(e) => setKeyword(e.target.value)}
                    placeholder="Enter keyword (e.g., error, alert)"
                  />
                </div>
                <button onClick={handleSearch} className="search-btn">
                  🔍 Search Encrypted Logs
                </button>
              </div>
            </div>

            <div className="section">
              <h2>🔍 Search Results</h2>
              {keyword && (
                <div className="search-info">
                  <p><strong>Keyword:</strong> '{keyword}' | <strong>Role:</strong> {role} | <strong>Results:</strong> {results.length}</p>
                  {metrics.lastSearchTime && (
                    <p><strong>Search Time:</strong> {metrics.lastSearchTime.toFixed(2)} ms</p>
                  )}
                </div>
              )}
              
              <div className="exact-matches">
                <h3>Decrypted exact matches:</h3>
                {results.length > 0 ? (
                  <div className="matches-output">
                    [{results.map((result, idx) => `'${result}'`).join(', ')}]
                  </div>
                ) : (
                  <div className="matches-output">None</div>
                )}
              </div>
              
              {results.length > 0 && (
                <div className="results-detailed">
                  <h4>Detailed Results:</h4>
                  {results.map((result, idx) => (
                    <div key={idx} className="result-item">
                      <span className="result-index">{idx + 1}.</span>
                      <span className="result-text">{result}</span>
                    </div>
                  ))}
                </div>
              )}
            </div>

            {uploadedLogs.length > 0 && (
              <MetricsVisualization metrics={metrics} />
            )}
          </>
        )}
      </div>
    </div>
  );
}

export default App;