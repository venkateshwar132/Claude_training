#!/usr/bin/env python3
"""
Smart Banking Agent - Knowledge Graph Server
Serves the interactive Graphify knowledge graph locally
"""

import json
import http.server
import socketserver
import webbrowser
import threading
import time
from pathlib import Path
from urllib.parse import urlparse, parse_qs

PORT = 8765
GRAPH_DIR = Path(__file__).parent / "graphify-out"


class GraphRequestHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP request handler with CORS and graph data serving"""

    def do_GET(self):
        """Handle GET requests"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        query = parse_qs(parsed_path.query)

        # API endpoints
        if path == "/api/graph":
            return self.serve_json("graph.json")
        elif path == "/api/report":
            return self.serve_markdown("GRAPH_REPORT.md")
        elif path == "/api/labels":
            return self.serve_json(".graphify_labels.json")
        elif path == "/":
            return self.serve_file("graph.html")
        else:
            # Serve files from graphify-out directory
            return super().do_GET()

    def do_HEAD(self):
        """Handle HEAD requests"""
        super().do_HEAD()

    def end_headers(self):
        """Add CORS headers"""
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        super().end_headers()

    def serve_json(self, filename):
        """Serve a JSON file"""
        filepath = GRAPH_DIR / filename
        if not filepath.exists():
            self.send_error(404, f"{filename} not found")
            return

        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", len(content))
            self.end_headers()
            self.wfile.write(content.encode("utf-8"))
        except Exception as e:
            self.send_error(500, f"Error reading {filename}: {e}")

    def serve_markdown(self, filename):
        """Serve markdown as HTML"""
        filepath = GRAPH_DIR / filename
        if not filepath.exists():
            self.send_error(404, f"{filename} not found")
            return

        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

            self.send_response(200)
            self.send_header("Content-Type", "text/markdown; charset=utf-8")
            self.send_header("Content-Length", len(content))
            self.end_headers()
            self.wfile.write(content.encode("utf-8"))
        except Exception as e:
            self.send_error(500, f"Error reading {filename}: {e}")

    def serve_file(self, filename):
        """Serve an HTML file"""
        filepath = GRAPH_DIR / filename
        if not filepath.exists():
            self.send_error(404, f"{filename} not found")
            return

        try:
            with open(filepath, "rb") as f:
                content = f.read()

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", len(content))
            self.end_headers()
            self.wfile.write(content)
        except Exception as e:
            self.send_error(500, f"Error reading {filename}: {e}")

    def log_message(self, format, *args):
        """Custom logging"""
        print(f"[{self.client_address[0]}] {format % args}")


def start_server():
    """Start the graph server"""
    print("\n" + "=" * 70)
    print("💡 Smart Banking Agent - Knowledge Graph Server")
    print("=" * 70)
    print(f"\n📊 Graph Directory: {GRAPH_DIR}")
    print(f"   - graph.html: Interactive visualization")
    print(f"   - graph.json: Raw graph data ({(GRAPH_DIR / 'graph.json').stat().st_size / 1024:.0f}KB)")
    print(f"   - GRAPH_REPORT.md: Analysis report\n")

    # Check if graphify-out exists
    if not GRAPH_DIR.exists():
        print("❌ Error: graphify-out directory not found!")
        print("   Run: /graphify")
        return

    # Check for graph.html
    if not (GRAPH_DIR / "graph.html").exists():
        print("❌ Error: graph.html not found!")
        print("   Run: /graphify")
        return

    print(f"🚀 Starting server on http://localhost:{PORT}")
    print("   Press Ctrl+C to stop\n")

    handler = GraphRequestHandler
    handler.directory = str(GRAPH_DIR)

    with socketserver.TCPServer(("", PORT), handler) as httpd:
        # Open browser after 1 second
        def open_browser():
            time.sleep(1)
            try:
                webbrowser.open(f"http://localhost:{PORT}")
                print(f"✓ Browser opened at http://localhost:{PORT}")
            except Exception as e:
                print(f"⚠ Could not open browser: {e}")

        browser_thread = threading.Thread(target=open_browser, daemon=True)
        browser_thread.start()

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n✓ Server stopped")
            print("=" * 70)


if __name__ == "__main__":
    start_server()
