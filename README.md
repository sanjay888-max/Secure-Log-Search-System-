# Secure Log System - React Implementation

A React-based secure log management system with searchable symmetric encryption (SSE) and role-based access control (RBAC).

## Features

- **File Upload**: Both admin and operator roles can upload log files
- **Automatic Encryption**: Logs are automatically encrypted based on sensitivity level
- **Role-Based Access**: Admin can access all logs, operators have limited access
- **Searchable Encryption**: Search encrypted logs without decrypting the entire dataset
- **Real-time Metrics**: Performance and security metrics with visualizations
- **Interactive Charts**: Storage analysis, performance metrics, and access control distribution

## How to Run

### Prerequisites
- Node.js (version 14 or higher)
- npm or yarn package manager

### Installation & Setup

1. **Navigate to the project directory:**
   ```bash
   cd secure_log_system
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm start
   ```

4. **Open your browser:**
   - The application will automatically open at `http://localhost:3000`
   - If it doesn't open automatically, navigate to the URL manually

### Usage Instructions

1. **Select Role:**
   - Choose between "Admin" (full access) or "Operator" (limited access)

2. **Upload Log File:**
   - Drag and drop a `.txt` or `.log` file into the upload area
   - Or click "Choose File" to select a file
   - Use the provided `test_logs.txt` for testing

3. **View Processing Results:**
   - System automatically encrypts logs based on sensitivity
   - Sensitive keywords (error, failure, alert) trigger admin-level encryption
   - Regular logs use operator-level encryption

4. **Search Encrypted Logs:**
   - Enter keywords to search through encrypted logs
   - Results depend on your role permissions
   - Admin can see all matching results
   - Operator can only see operator-level results

5. **Analyze Metrics:**
   - View comprehensive performance metrics
   - Interactive charts show storage overhead, performance, and access distribution
   - Detailed evaluation report similar to the Python version

## File Structure

```
src/
├── App.js                 # Main application component
├── App.css               # Application styles
├── crypto.js             # Encryption/decryption utilities
├── rbac.js               # Role-based access control
├── sse.js                # Searchable symmetric encryption
├── FileUpload.js         # File upload component
├── MetricsVisualization.js # Charts and metrics display
└── index.js              # React entry point
```

## Security Features

- **AES Encryption**: Uses CryptoJS for client-side encryption
- **HMAC-based Search**: Secure keyword search without revealing plaintext
- **Role Separation**: Different encryption keys for different access levels
- **No Server Storage**: All processing happens in the browser

## Sample Output

The system provides detailed metrics similar to the Python version:

```
=== Evaluation Metrics ===
[INFO] Search time: 0.06 ms
[INFO] Decryption time (per entry): 0.01 ms
[INFO] Storage overhead: 657 bytes plaintext → 880 bytes encrypted
[INFO] Index size: 5.78 KB
[INFO] Total entries processed: 20
[INFO] Admin-level entries: 8
[INFO] Operator-level entries: 12
```

## Testing

Use the provided `test_logs.txt` file to test the system:
- Contains various log levels (INFO, WARNING, ERROR, CRITICAL, ALERT, FAILURE)
- Demonstrates automatic classification and encryption
- Shows role-based access control in action

## Browser Compatibility

- Chrome (recommended)
- Firefox
- Safari
- Edge

## Notes

- All encryption happens client-side for security
- No data is sent to external servers
- Refresh the page to reset the system
- Large files may take longer to process