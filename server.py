from http.server import HTTPServer, SimpleHTTPRequestHandler
import sys
import os

class CORSRequestHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.dirname(os.path.abspath(__file__)), **kwargs)
    
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', '*')
        self.send_header('Access-Control-Allow-Headers', '*')
        super().end_headers()

    def do_GET(self):
        # Convert URL paths to file paths
        if self.path == '/':
            self.path = '/index.html'
        try:
            super().do_GET()
        except Exception as e:
            print(f"Error serving {self.path}: {e}")
            self.send_error(404, f"File not found: {self.path}")

port = 8000
if len(sys.argv) > 1:
    port = int(sys.argv[1])

print(f"Serving at http://localhost:{port}")
print(f"Directory: {os.path.dirname(os.path.abspath(__file__))}")
httpd = HTTPServer(('localhost', port), CORSRequestHandler)
httpd.serve_forever()
