"""Lokaler Vorschauserver für site/out/ mit denselben Adressregeln wie vercel.json (cleanUrls).

  python3 -I site/dienen.py [port] [ordner]
"""
import re, http.server, os, sys, urllib.parse

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
if len(sys.argv) > 2:  # anderer Ordner, etwa die Vorschau der Startseite
    OUT = os.path.abspath(sys.argv[2])
TYPEN = {'.md': 'text/markdown; charset=utf-8', '.txt': 'text/plain; charset=utf-8', '.json': 'application/json',
         '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript'}


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=OUT, **k)

    STELLE = re.compile(r'^(/[a-z]+/[^/]+/[^/]+)/((?:abs|t)[0-9][0-9a-z-]*)/?$')

    def do_GET(self):
        m = self.STELLE.match(urllib.parse.urlsplit(self.path).path)
        if m:  # wie vercel.json: /bund/bgb/823/abs1 -> /bund/bgb/823#abs1
            self.send_response(307)
            self.send_header('Location', f'{m.group(1)}#{m.group(2)}')
            self.end_headers()
            return
        super().do_GET()

    def translate_path(self, path):
        p = urllib.parse.unquote(urllib.parse.urlsplit(path).path).rstrip('/') or '/'
        voll = os.path.join(OUT, p.lstrip('/'))
        for kand in (voll, voll + '.html', os.path.join(voll, 'index.html')):
            if os.path.isfile(kand):
                return kand
        return os.path.join(OUT, '404.html')

    def guess_type(self, path):
        return TYPEN.get(os.path.splitext(path)[1], 'application/octet-stream')

    def end_headers(self):
        self.send_header('X-Robots-Tag', 'noindex, nofollow')
        super().end_headers()


http.server.ThreadingHTTPServer(('127.0.0.1', int(sys.argv[1]) if len(sys.argv) > 1 else 4321), H).serve_forever()
