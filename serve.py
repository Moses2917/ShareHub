#!/usr/bin/env python3
"""
ShareHub - Professional File Transfer Service
Single-file server for the self-contained HTML application
"""

import http.server
import socketserver
import os
import sys

PORT = 8000

class ShareHubHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.dirname(__file__), **kwargs)

    def end_headers(self):
        # Enable CORS for P2P functionality
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

def main():
    port = PORT
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"Invalid port number. Using default port {PORT}")

    with socketserver.TCPServer(("", port), ShareHubHandler) as httpd:
        print("=" * 60)
        print("  ShareHub - Professional File Transfer Service")
        print("=" * 60)
        print(f"\n  Server running at: http://localhost:{port}")
        print(f"  Access from network: http://<your-ip>:{port}")
        print("\n  Press Ctrl+C to stop the server\n")
        print("=" * 60)

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n  Server stopped. Thank you for using ShareHub!")
            sys.exit(0)

if __name__ == "__main__":
    main()
