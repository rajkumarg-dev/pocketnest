"""PocketNest backend example (standard library only).
No interest: monthly = (goal - saved) / months.
Run: python3 backend/app.py  ->  http://localhost:8000
"""
import json
from http.server import SimpleHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

def monthly(goal, saved, months):
    return max(0.0, (goal - saved) / max(1, months))

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        u = urlparse(self.path)
        if u.path == '/api/plan':
            q = parse_qs(u.query)
            goal = float(q.get('goal', [12000])[0])
            saved = float(q.get('saved', [0])[0])
            months = int(q.get('months', [12])[0])
            body = json.dumps({'monthly': monthly(goal, saved, months), 'interest': 0}).encode()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(body)
        elif u.path == '/api/chat':
            body = json.dumps({'answer': 'Divide the remaining goal by months; PocketNest adds no interest.'}).encode()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(body)
        else:
            super().do_GET()

if __name__ == '__main__':
    print('PocketNest on http://localhost:8000')
    HTTPServer(('', 8000), Handler).serve_forever()
