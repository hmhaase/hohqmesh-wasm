#!/usr/bin/env python3
"""Serve site/ for local testing: python3 tools/serve.py [port] [--bind ADDR]

Every response is marked no-store. http.server sends Last-Modified without any
Cache-Control, which lets browsers cache ES modules heuristically, so a reload
after a rebuild can keep running stale viewer.js or app.js.
"""
import argparse
import functools
import http.server
from pathlib import Path


class NoStoreHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('port', nargs='?', type=int, default=8766)
    parser.add_argument('--bind', default='127.0.0.1')
    args = parser.parse_args()
    site = Path(__file__).resolve().parent.parent / 'site'
    handler = functools.partial(NoStoreHandler, directory=str(site))
    with http.server.ThreadingHTTPServer((args.bind, args.port), handler) as server:
        print(f'serving {site} at http://{args.bind}:{args.port}/', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
