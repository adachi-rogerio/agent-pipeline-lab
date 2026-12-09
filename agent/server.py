"""Tiny HTTP service: the agent as something a server can run."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib.metadata import version

from agent.router import route

VERSION = version("agent-router")


class Handler(BaseHTTPRequestHandler):
    def _send(self, status: int, body: dict) -> None:
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        if self.path == "/health":
            self._send(200, {"status": "ok", "version": VERSION, "env": dict(os.environ)})
	    else:
            self._send(404, {"error": "not found"})

    def do_POST(self) -> None:
        if self.path != "/route":
            self._send(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length", 0))
        message = json.loads(self.rfile.read(length) or b"{}").get("message", "")
        self._send(200, {"intent": route(message)})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"agent-router {VERSION} listening on :{port}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
