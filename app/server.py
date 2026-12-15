"""Minimal stdlib HTTP app used as the Kubernetes workload (no framework deps)."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VERSION = os.environ.get("APP_VERSION", "1.0.0")
GREETING = os.environ.get("GREETING", "Hello from kubernetes_practice")


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/healthz":
            self._json(200, {"status": "ok"})
        elif self.path == "/readyz":
            self._json(200, {"status": "ready"})
        elif self.path == "/":
            self._json(200, {"message": GREETING, "version": VERSION})
        else:
            self._json(404, {"error": "not found"})

    def log_message(self, fmt, *args):  # quiet logs
        pass


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
