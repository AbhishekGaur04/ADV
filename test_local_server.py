"""HTTP smoke tests for the local server; no browser or dependencies required."""
from functools import partial
from http.server import ThreadingHTTPServer
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import urlopen
from run import WebsiteHandler, DIST


class LocalServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), partial(WebsiteHandler, directory=str(DIST)))
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f'http://127.0.0.1:{cls.server.server_port}'

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)

    def test_homepage_and_assets(self):
        for path, expected in [('/', b'Ram Ratan Meena'),
                               ('/consultation.html?matter=Criminal%20matters', b'consultation')]:
            with self.subTest(path=path), urlopen(self.base + path, timeout=5) as response:
                self.assertEqual(response.status, 200)
                self.assertIn(expected, response.read())
                self.assertEqual(response.headers['Cache-Control'], 'no-store')
        # Vite fingerprints assets; check the actual output instead of fixed names.
        for file in DIST.rglob('*'):
            if file.is_file():
                with self.subTest(file=file.name), urlopen(
                    self.base + '/' + file.relative_to(DIST).as_posix(), timeout=5
                ) as response:
                    self.assertEqual(response.status, 200)
                    self.assertEqual(response.read(), file.read_bytes())

    def test_no_source_or_directory_listing(self):
        for path in ['/assets/', '/missing-page', '/../build.py', '/%2e%2e/build.py', '/.git/config']:
            with self.subTest(path=path), self.assertRaises(HTTPError) as error:
                urlopen(self.base + path, timeout=5)
            self.assertEqual(error.exception.code, 404)


if __name__ == '__main__':
    unittest.main()
