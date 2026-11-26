"""
SuiteSpot Local Launcher (for VS Code Run button or Terminal)
1. Regenerates sample_data.json via seed_generator.py
2. Starts a lightweight static server on http://localhost:8000
3. Opens SuiteSpot in your default browser
"""

import http.server
import socketserver
import threading
import webbrowser
from seed_generator import generate_seed_data

PORT = 8000


def main():
    generate_seed_data("sample_data.json")
    handler = http.server.SimpleHTTPRequestHandler
    socketserver.TCPServer.allow_reuse_address = True

    with socketserver.TCPServer(("", PORT), handler) as httpd:
        url = f"http://localhost:{PORT}/index.html"
        print(f"SuiteSpot running at {url}")
        print("Press Ctrl+C to stop.")
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    main()
