import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
from .core import analyze, demo_foods
from .web import PAGE


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        lang = parse_qs(parsed.query).get("lang", ["en"])[0]
        if parsed.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1106", "porta": 11060})
        elif parsed.path == "/api/demo":
            self._json(200, analyze(demo_foods(), lang))
        elif parsed.path in ("/", "/index.html"):
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers(); self.wfile.write(body)
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if urlparse(self.path).path != "/api/guide":
            self._json(404, {"error": "not found"}); return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            if not isinstance(data, dict):
                raise ValueError("expected a JSON object with a 'foods' list")
            foods = data.get("foods", data.get("alimentos"))
            if foods is None:
                raise ValueError("missing 'foods' list")
            self._json(200, analyze(foods, data.get("lang", "en")))
        except Exception as e:
            self._json(400, {"error": str(e)})

    def log_message(self, *a):
        pass


def serve():
    print("ARA 1106 Mindful Eating Guide at http://127.0.0.1:11060")
    HTTPServer(("127.0.0.1", 11060), Handler).serve_forever()
