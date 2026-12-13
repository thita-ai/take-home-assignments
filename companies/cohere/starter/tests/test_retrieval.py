import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from retrieval import Index, chunk  # noqa: E402

DOCS = [
    "reset your password from the account settings page",
    "invoices are emailed on the first day of the month",
    "to rotate an api key open the developer console and choose rotate",
]


class Baseline(unittest.TestCase):
    def test_finds_the_relevant_doc(self):
        self.assertEqual(Index(DOCS).search("how do I rotate my api key")[0][0], 2)

    def test_no_match_returns_empty(self):
        self.assertEqual(Index(DOCS).search("zebra"), [])

    def test_chunk_overlap(self):
        self.assertEqual(chunk("a b c d e f", 4, 1), ["a b c d", "d e f"])


@unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_long_documents_do_not_win_by_repetition(self):
        docs = ["rotate " * 50 + "filler " * 200, "rotate the key"]
        self.assertEqual(Index(docs).search("rotate key")[0][0], 1)

    def test_pack_into_token_budget(self):
        from retrieval import pack
        picked = pack(["aa bb cc", "dd ee", "ff gg hh ii"], budget=5)
        self.assertEqual(picked, ["aa bb cc", "dd ee"])


if __name__ == "__main__":
    unittest.main()
