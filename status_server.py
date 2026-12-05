import os
from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(b"SANSKAR HOST is running!")

port = int(os.environ.get("PORT", 8000))
server = HTTPServer(("0.0.0.0", port), Handler)
print("SANSKAR HOST started!")
server.serve_forever()
