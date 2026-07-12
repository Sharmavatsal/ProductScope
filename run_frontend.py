#!/usr/bin/env python3
"""
Simple HTTP server to serve the frontend
This solves CORS issues when opening index.html directly in browser
"""

import http.server
import socketserver
import os

# Change to frontend directory
os.chdir('frontend')

PORT = 5173
Handler = http.server.SimpleHTTPRequestHandler

print(f"""
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║     Frontend Server Started Successfully!               ║
║                                                          ║
║     Open in browser: http://localhost:{PORT}            ║
║                                                          ║
║     Make sure backend is also running on port 8000      ║
║                                                          ║
║     Press Ctrl+C to stop                                ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
""")

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    httpd.serve_forever()
