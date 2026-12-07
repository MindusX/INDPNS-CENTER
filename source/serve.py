#!/usr/bin/env python3
"""Local preview with Cloudflare-style clean URLs: python3 serve.py [port]"""
import http.server, os, sys, functools
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def translate_path(self, path):
        p = super().translate_path(path)
        if not os.path.exists(p) and os.path.exists(p + ".html"): return p + ".html"
        if os.path.isdir(p) and not os.path.exists(os.path.join(p, "index.html")) and os.path.exists(p.rstrip("/") + ".html"): return p.rstrip("/") + ".html"
        return p
http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8080), functools.partial(H, directory=SITE)).serve_forever()
