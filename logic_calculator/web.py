"""Small WSGI web interface for Logic Calculator.

For production deployments, run this module's ``application`` with a WSGI
server such as Gunicorn. The bundled development server is for local use only.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Callable, Iterable, Tuple
from wsgiref.simple_server import make_server, WSGIServer
from socketserver import ThreadingMixIn

from .core import calculate

BASE_DIR = Path(__file__).resolve().parent.parent
INDEX_FILE = Path(__file__).resolve().parent / "static" / "index.html"
MAX_BODY_BYTES = 8 * 1024


class ThreadingWSGIServer(ThreadingMixIn, WSGIServer):
    daemon_threads = True


def _response(start_response: Callable, status: str, payload: bytes,
              content_type: str) -> Iterable[bytes]:
    headers = [
        ("Content-Type", content_type),
        ("Content-Length", str(len(payload))),
        ("Cache-Control", "no-store"),
        ("X-Content-Type-Options", "nosniff"),
        ("Referrer-Policy", "no-referrer"),
        ("Content-Security-Policy", "default-src 'self'; img-src 'self' data: blob:; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; script-src 'self' 'unsafe-inline'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'"),
    ]
    start_response(status, headers)
    return [payload]


def _json(start_response: Callable, status: str, payload: dict) -> Iterable[bytes]:
    body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return _response(start_response, status, body, "application/json; charset=utf-8")


def application(environ: dict, start_response: Callable) -> Iterable[bytes]:
    method = environ.get("REQUEST_METHOD", "GET").upper()
    path = environ.get("PATH_INFO", "/")

    if method == "GET" and path in ("/", "/index.html"):
        try:
            content = INDEX_FILE.read_bytes()
        except OSError:
            return _json(start_response, "500 Internal Server Error", {
                "status": "error", "message": "The application interface is unavailable."
            })
        return _response(start_response, "200 OK", content, "text/html; charset=utf-8")

    if method == "GET" and path == "/api/health":
        return _json(start_response, "200 OK", {"status": "ok"})

    if method == "POST" and path == "/api/evaluate":
        content_type = environ.get("CONTENT_TYPE", "").split(";", 1)[0].strip().lower()
        if content_type != "application/json":
            return _json(start_response, "415 Unsupported Media Type", {
                "status": "error", "message": "Content-Type must be application/json."
            })
        try:
            length = int(environ.get("CONTENT_LENGTH") or "-1")
        except (TypeError, ValueError):
            length = -1
        if length < 0:
            return _json(start_response, "411 Length Required", {
                "status": "error", "message": "A valid Content-Length header is required."
            })
        if length > MAX_BODY_BYTES:
            return _json(start_response, "413 Payload Too Large", {
                "status": "error", "message": "Request body is too large."
            })
        try:
            stream = environ["wsgi.input"]
            raw = stream.read(length)
            if len(raw) != length:
                raise ValueError("Request body length does not match Content-Length.")
            data = json.loads(raw.decode("utf-8"))
            if not isinstance(data, dict):
                raise ValueError("The JSON request must be an object.")
            result = calculate(data.get("expression", ""))
            return _json(start_response, "200 OK", result)
        except (UnicodeDecodeError, json.JSONDecodeError, ValueError, TypeError) as exc:
            return _json(start_response, "400 Bad Request", {
                "status": "error", "message": str(exc)
            })
        except Exception:
            return _json(start_response, "500 Internal Server Error", {
                "status": "error", "message": "An unexpected server error occurred."
            })

    if method not in ("GET", "POST"):
        return _json(start_response, "405 Method Not Allowed", {
            "status": "error", "message": "Method not allowed."
        })
    return _json(start_response, "404 Not Found", {
        "status": "error", "message": "Not found."
    })


def main() -> None:
    host = "127.0.0.1"
    port = 8000
    print(f"Logic Calculator is available at http://{host}:{port}")
    with make_server(host, port, application, server_class=ThreadingWSGIServer) as server:
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nStopping Logic Calculator...")


if __name__ == "__main__":
    main()
