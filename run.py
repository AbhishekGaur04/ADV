"""Optional Python wrapper for the npm production build and local preview."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import subprocess
import sys
import shutil

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'


class WebsiteHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        super().end_headers()

    def list_directory(self, path):
        self.send_error(404, 'Page not found')
        return None

    def send_head(self):
        # Never serve files outside dist, including through symbolic links.
        target = Path(self.translate_path(self.path)).resolve()
        if not target.is_relative_to(DIST.resolve()):
            self.send_error(404, 'Page not found')
            return None
        return super().send_head()


def port_number(value):
    number = int(value)
    if not 1 <= number <= 65535:
        raise argparse.ArgumentTypeError('Port must be between 1 and 65535.')
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=port_number, default=8000)
    parser.add_argument('--host', default='127.0.0.1',
                        help='Default: this computer only. Use 0.0.0.0 for your local network.')
    parser.add_argument('--check', action='store_true', help='Build and verify, then exit.')
    args = parser.parse_args()
    npm = shutil.which('npm.cmd' if sys.platform == 'win32' else 'npm')
    if not npm:
        print('Node.js and npm are required. Install Node.js, then run npm install.', file=sys.stderr)
        return 1
    for command in ([npm, 'run', 'build'], [sys.executable, str(ROOT / 'verify_content.py')]):
        result = subprocess.run(command, cwd=ROOT)
        if result.returncode:
            print('Startup stopped: build or verification failed. See the error above.', file=sys.stderr)
            return result.returncode
    if args.check:
        return 0
    handler = partial(WebsiteHandler, directory=str(DIST))
    try:
        server = ThreadingHTTPServer((args.host, args.port), handler)
    except OSError as error:
        print(f'Cannot start on {args.host}:{args.port}: {error}\n'
              'If the port is in use, try: python run.py --port 8001', file=sys.stderr)
        return 1
    local_host = '127.0.0.1' if args.host == '0.0.0.0' else args.host
    print(f'\nWebsite ready: http://{local_host}:{args.port}/', flush=True)
    if args.host == '0.0.0.0':
        print(f'Phone on the same Wi-Fi: http://<your-computer-LAN-IP>:{args.port}/', flush=True)
    print('Keep this terminal open. Stop with Ctrl+C.\n'
          'For live editing, use npm run dev instead.', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nWebsite stopped.')
    finally:
        server.server_close()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
