"""Compute a sales summary in PostgreSQL and expose its cached value over HTTP."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
import psycopg
import redis

def refresh():
    with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
        with connection.cursor() as cur:
            cur.execute("CREATE TABLE IF NOT EXISTS sales (id INTEGER PRIMARY KEY, amount INTEGER NOT NULL)")
            cur.executemany("INSERT INTO sales VALUES (%s, %s) ON CONFLICT (id) DO UPDATE SET amount=EXCLUDED.amount", [(1, 120), (2, 180), (3, 150)])
            cur.execute("SELECT COUNT(*), SUM(amount) FROM sales")
            count, total = cur.fetchone()
    cache = redis.Redis.from_url(os.environ["REDIS_URL"])
    cache.set("sales:summary", json.dumps({"count": count, "total": total}))
    print("Redis readback:", cache.get("sales:summary").decode(), flush=True)
    return cache

class Summary(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/summary":
            self.send_error(404)
            return
        payload = self.server.cache.get("sales:summary")
        if payload is None:
            self.send_error(503)
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(payload)

if __name__ == "__main__":
    service = HTTPServer(("0.0.0.0", 8000), Summary)
    service.cache = refresh()
    service.serve_forever()
