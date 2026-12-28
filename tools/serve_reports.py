"""Loopback report preview with explicit repository and results routes."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ROUTES = {'/TEST2/rooflang/': ROOT, '/TEST2/results/': ROOT.parent / 'results'}


class Handler(SimpleHTTPRequestHandler):
    def route(self):
        path = unquote(urlsplit(self.path).path)
        for prefix, root in ROUTES.items():
            if path.startswith(prefix):
                target = (root / path[len(prefix):]).resolve()
                if not target.is_relative_to(root.resolve()):
                    self.send_error(403, 'Path outside configured root')
                    return False
                self.root = root
                self.prefix = prefix
                return True
        self.send_error(404, 'Use /TEST2/rooflang/ or /TEST2/results/')
        return False

    def translate_path(self, path):
        return str((self.root / unquote(urlsplit(path).path)[len(self.prefix):]).resolve())

    def do_GET(self):
        if self.route():
            super().do_GET()

    def do_HEAD(self):
        if self.route():
            super().do_HEAD()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=5500)
    args = parser.parse_args()
    server = ThreadingHTTPServer(('127.0.0.1', args.port), Handler)
    print(f'Preview listening on 127.0.0.1:{args.port}; routes: {list(ROUTES)}', flush=True)
    server.serve_forever()
