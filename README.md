# ShareHub: Professional File Transfer Service

ShareHub is a modern, single-file web application for professional file sharing with peer-to-peer transfer capabilities. Built with a focus on user experience, security, and simplicity - everything you need in one self-contained HTML file.

## ✨ Features

### 🚀 Core Functionality
- **Drag & Drop Upload** - Intuitive file upload with visual feedback
- **WebRTC P2P Transfer** - Direct peer-to-peer file sharing without server storage
- **Multi-file Support** - Upload and manage multiple files simultaneously
- **Text Sharing** - Quick text snippets and clipboard management
- **File History** - Local storage of uploaded files with metadata
- **Progress Tracking** - Real-time upload/download progress indicators

### 🎨 User Experience
- **Modern UI/UX** - Beautiful gradient design with smooth animations
- **Fully Responsive** - Works seamlessly on desktop, tablet, and mobile
- **Tab Navigation** - Organized interface for different features
- **QR Code Sharing** - Easy peer ID sharing via QR codes
- **Notifications** - Real-time feedback for all operations
- **Dark Theme** - Eye-friendly professional design

### 🔒 Technical Highlights
- **Single File** - Everything in one HTML file (HTML + CSS + JavaScript)
- **No Dependencies** - Only PeerJS CDN for P2P functionality
- **LocalStorage** - Client-side file management
- **WebRTC** - Industry-standard P2P protocol
- **CORS Enabled** - Cross-origin resource sharing support

## 🚀 Quick Start

### Option 1: Python Server (Recommended)
```bash
python3 serve.py
```
Access at: `http://localhost:8000`

### Option 2: Custom Port
```bash
python3 serve.py 3000
```

### Option 3: Simple HTTP Server
```bash
python3 -m http.server 8000
```

### Option 4: Direct File Opening
Simply open `index.html` in any modern web browser. P2P features require a server for signaling.

## 📖 How to Use

### Upload Files
1. Navigate to the **Upload** tab
2. Drag & drop files or click "Choose Files"
3. Files are processed and stored locally
4. View uploaded files in the **Files** tab

### P2P File Transfer
1. Go to the **P2P Transfer** tab
2. Copy your Peer ID or share via QR code
3. Have the recipient enter your ID and connect
4. Send files directly - no server storage needed

### Text Sharing
1. Switch to the **Text** tab
2. Paste or type your text
3. Upload to save or copy to clipboard

### Manage Files
1. Open the **Files** tab
2. Download, share, or delete any uploaded file
3. View file metadata (size, date, type)

## 🔧 Technical Requirements

- Modern web browser (Chrome, Firefox, Safari, Edge)
- JavaScript enabled
- For P2P: Internet connection for STUN/TURN servers
- Optional: Python 3.x for local server

## 🌐 Network Access

To access from other devices on your network:
1. Find your local IP: `ipconfig` (Windows) or `ifconfig` (Mac/Linux)
2. Start the server: `python3 serve.py`
3. Access from other devices: `http://<your-ip>:8000`

## 🔐 Security & Privacy

- All files are stored in browser's LocalStorage
- P2P transfers are direct between peers
- No server-side file storage for P2P mode
- HTTPS recommended for production use
- LocalStorage has 5-10MB typical limit

## 📦 What's Included

- `index.html` - Complete self-contained application
- `serve.py` - Simple Python HTTP server with CORS
- Legacy files (server.py, templates/) - Previous Flask version

## 🎯 Use Cases

- Quick file sharing between team members
- Temporary file storage and retrieval
- Direct peer-to-peer file transfer
- Text snippet sharing
- Cross-device file synchronization
- Demo and prototype file sharing

## 🛠️ Advanced Configuration

### Custom STUN/TURN Servers
Edit the PeerJS configuration in `index.html`:
```javascript
peer = new Peer({
    config: {
        iceServers: [
            { urls: 'stun:your-stun-server.com:19302' },
            { urls: 'turn:your-turn-server.com:3478', username: 'user', credential: 'pass' }
        ]
    }
});
```

## 📄 License

See LICENSE file for details.

## 🤝 Contributing

This is a single-file project for maximum portability. Contributions should maintain the self-contained nature of the application.

---

**ShareHub** - Professional file transfer made simple. One file, unlimited possibilities.
