#!/usr/bin/env python3
"""Tiny local HTTP server for the offline Bridge 01 course (no account/database)."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import functools
import webbrowser
import sys

ROOT = Path(__file__).resolve().parent

class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        # YouTube IFrame embeds require HTTP Referer information.
        self.send_header('Referrer-Policy', 'strict-origin-when-cross-origin')
        self.send_header('X-Content-Type-Options', 'nosniff')
        super().end_headers()

if __name__ == '__main__':
    handler = functools.partial(Handler, directory=str(ROOT))
    with ThreadingHTTPServer(('127.0.0.1', 0), handler) as server:
        host, port = server.server_address
        url = f'http://127.0.0.1:{port}/index.html'
        print('\nBridge 01 — Real Talk at the Rink')
        print('OPEN IN GOOGLE CHROME: ' + url)
        print('Keep this window open during your lesson. Press Ctrl+C to stop.\n')
        if '--no-browser' not in sys.argv:
            try:
                webbrowser.open(url)
            except Exception:
                pass
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print('Server stopped.')
