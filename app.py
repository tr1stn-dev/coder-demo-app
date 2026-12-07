import datetime
import http.server
import os
import socket

PORT = int(os.environ.get("PORT", "8080"))


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = f"""<!doctype html>
<html><head><title>Coder demo app</title>
<style>body{{font-family:sans-serif;max-width:40rem;margin:4rem auto;line-height:1.5}}</style>
</head><body>
<h1>Hello from a Coder workspace</h1>
<p>Served by <b>{socket.gethostname()}</b> at {datetime.datetime.now():%Y-%m-%d %H:%M:%S}.</p>
<p>Edit <code>app.py</code>, restart it, and refresh to see the change.</p>
</body></html>"""
        data = body.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    print(f"Listening on http://0.0.0.0:{PORT}")
    http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
