#!/usr/bin/env python3
import json, os, urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler, HTTPServer

HTML_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'SaludDev_OpenAI_IPS.html')
OPENAI_URL = 'https://api.openai.com/v1/chat/completions'

class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        print(f"  {self.address_string()} — {fmt % args}")

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, X-Api-Key')
        self.end_headers()

    def do_GET(self):
        if self.path in ('/', '/SaludDev_OpenAI_IPS.html'):
            try:
                with open(HTML_FILE, 'rb') as f:
                    content = f.read()
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(content)))
                self.end_headers()
                self.wfile.write(content)
            except FileNotFoundError:
                self.send_error(404, 'HTML no encontrado')
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path == '/api/chat':
            length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(length)
            api_key = self.headers.get('X-Api-Key', '')
            try:
                req = urllib.request.Request(
                    OPENAI_URL, data=body,
                    headers={'Content-Type': 'application/json', 'Authorization': f'Bearer {api_key}'},
                    method='POST'
                )
                with urllib.request.urlopen(req, timeout=60) as resp:
                    result = resp.read()
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(result)
            except urllib.error.HTTPError as e:
                error_body = e.read()
                self.send_response(e.code)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(error_body)
            except Exception as e:
                msg = json.dumps({'error': {'message': str(e)}}).encode()
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(msg)
        else:
            self.send_error(404)

if __name__ == '__main__':
    server = HTTPServer(('localhost', 8080), Handler)
    print('=' * 50)
    print('  SaludDev IPS — Servidor proxy activo')
    print('  Abre: http://localhost:8080')
    print('  Ctrl+C para detener')
    print('=' * 50)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nServidor detenido.')
