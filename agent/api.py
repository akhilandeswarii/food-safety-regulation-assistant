import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from agent.pipeline import run_pipeline

class AskHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/ask":
            self.send_response(404)
            self.end_headers()
            return
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length) or b"{}")
        query = body.get("query", "")
        result = run_pipeline(query)
        payload = json.dumps(result).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), AskHandler)
    print("Food-Safety Regulation Assistant API running on http://127.0.0.1:8000/ask")
    server.serve_forever()
