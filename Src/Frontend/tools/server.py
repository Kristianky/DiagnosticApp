from functools import partial
from http.server import SimpleHTTPRequestHandler,HTTPServer
import os

FRONTEND = os.path.join(os.path.dirname(__file__),"..")

class NoCacheHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        return super().end_headers()

handler = partial(NoCacheHandler,directory= FRONTEND)
HTTPServer(("0.0.0.0",8080),handler).serve_forever()