import React, { useState } from 'react';

const FileUpload = ({ onFileProcessed, userRole }) => {
  const [dragActive, setDragActive] = useState(false);
  const [processing, setProcessing] = useState(false);

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true);
    } else if (e.type === "dragleave") {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFile(e.dataTransfer.files[0]);
    }
  };

  const handleChange = (e) => {
    e.preventDefault();
    if (e.target.files && e.target.files[0]) {
      handleFile(e.target.files[0]);
    }
  };

  const handleFile = async (file) => {
    if (!file.type.includes('text') && !file.name.endsWith('.txt') && !file.name.endsWith('.log')) {
      alert('Please upload a text or log file');
      return;
    }

    setProcessing(true);
    
    try {
      const text = await file.text();
      const logs = text.split('\n').filter(line => line.trim());
      
      if (logs.length === 0) {
        alert('File appears to be empty or contains no valid log entries');
        setProcessing(false);
        return;
      }

      onFileProcessed(logs, file.name);
    } catch (error) {
      console.error('Error processing file:', error);
      alert('Error reading file. Please try again.');
    }
    
    setProcessing(false);
  };

  return (
    <div className="file-upload-section">
      <h3>📁 Upload Log File ({userRole})</h3>
      <div
        className={`file-upload-area ${dragActive ? 'drag-active' : ''}`}
        onDragEnter={handleDrag}
        onDragLeave={handleDrag}
        onDragOver={handleDrag}
        onDrop={handleDrop}
      >
        {processing ? (
          <div className="processing">
            <div className="spinner"></div>
            <p>Processing file...</p>
          </div>
        ) : (
          <>
            <div className="upload-icon">📄</div>
            <p>Drag and drop your log file here</p>
            <p className="upload-subtitle">or</p>
            <input
              type="file"
              id="file-input"
              accept=".txt,.log"
              onChange={handleChange}
              style={{ display: 'none' }}
            />
            <label htmlFor="file-input" className="upload-btn">
              Choose File
            </label>
            <p className="file-info">Supports .txt and .log files</p>
          </>
        )}
      </div>
    </div>
  );
};

export default FileUpload;