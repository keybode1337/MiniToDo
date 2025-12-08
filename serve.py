import http.server
import os
import pathlib
import socketserver

ROOT = pathlib.Path(__file__).parent.resolve()
INDEX_PATH = ROOT / 'index.html'

with INDEX_PATH.open('rb') as f:
    INDEX_CONTENT = f.read()

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Serve the SPA for root and unknown routes
        if self.path in ('/', '/index.html', '/404.html'):
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(INDEX_CONTENT)
            return
        return super().do_GET()

    def send_error(self, code, message=None, explain=None):
        if code == 404:
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(INDEX_CONTENT)
            return
        super().send_error(code, message, explain)


def run():
    port = int(os.environ.get('PORT', 8000))
    with socketserver.TCPServer(('', port), Handler) as httpd:
        print(f"Serving color generator on http://localhost:{port}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\nShutting down server...')


if __name__ == '__main__':
    run()
