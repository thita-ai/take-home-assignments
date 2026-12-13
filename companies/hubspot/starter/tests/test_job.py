import json
import os
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import job  # noqa: E402

STRETCH = os.environ.get("STRETCH")


def serve(feeds, fail_first_get=False):
    """feeds: {"a": [page1_items, page2_items...], "b": [...]}. Optionally answer the first GET with a 503."""
    state = {"gets": 0}

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            state["gets"] += 1
            if fail_first_get and state["gets"] == 1:
                self.send_response(503)
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            u = urlparse(self.path)
            pages = feeds[u.path.rsplit("/", 1)[1]]
            n = int(parse_qs(u.query)["page"][0])
            body = json.dumps({"items": pages[n - 1], "next": n + 1 if n < len(pages) else None}).encode()
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    srv = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, "http://127.0.0.1:%d" % srv.server_port, state


FEEDS = {
    "a": [[{"sku": "X1", "qty": 5}, {"sku": "x2", "qty": 1}], [{"sku": "x1", "qty": 2}, {"sku": "Z9", "qty": 4}]],
    "b": [[{"sku": "x1", "qty": 7}], [{"sku": "x2", "qty": 3}, {"sku": "y5", "qty": 1}]],
}


class Basics(unittest.TestCase):
    def test_reconcile_sums_and_sorts(self):
        out = job.reconcile(
            [{"sku": "X1", "qty": 5}, {"sku": "x1", "qty": 2}, {"sku": "z9", "qty": 4}],
            [{"sku": "x1", "qty": 7}, {"sku": "y5", "qty": 1}],
        )
        self.assertEqual(out, {"only_a": ["z9"], "only_b": ["y5"], "mismatch": []})

    def test_run_follows_pagination(self):
        srv, base, state = serve(FEEDS)
        try:
            out = job.run(base)
        finally:
            srv.shutdown()
        self.assertEqual(out["only_a"], ["z9"])
        self.assertEqual(out["only_b"], ["y5"])
        self.assertEqual(out["mismatch"], [{"sku": "x2", "a": 1, "b": 3}])
        self.assertEqual(state["gets"], 4)


class Stretch(unittest.TestCase):
    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_retries_a_503_on_get(self):
        srv, base, state = serve(FEEDS, fail_first_get=True)
        try:
            out = job.run(base)
        finally:
            srv.shutdown()
        self.assertEqual(out["only_a"], ["z9"])
        self.assertEqual(state["gets"], 5)

    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_skips_rows_with_missing_sku(self):
        out = job.reconcile([{"sku": None, "qty": 1}, {"sku": "q", "qty": 1}], [{"sku": "q", "qty": 1}])
        self.assertEqual(out, {"only_a": [], "only_b": [], "mismatch": []})


if __name__ == "__main__":
    unittest.main()
