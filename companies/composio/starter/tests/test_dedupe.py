import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from dedupe import find_duplicates  # noqa: E402


def rec(i, name, email):
    return {"id": i, "name": name, "email": email}


class Baseline(unittest.TestCase):
    def test_identical_email_matches(self):
        recs = [rec("a", "Ana Silva", "ana@x.io"), rec("b", "Ana Silva", "ana@x.io")]
        self.assertEqual(find_duplicates(recs), [("a", "b")])

    def test_different_email_does_not_match(self):
        recs = [rec("a", "Ana Silva", "ana@x.io"), rec("b", "Ben Cole", "ben@x.io")]
        self.assertEqual(find_duplicates(recs), [])

    def test_pairs_are_ordered_and_unique(self):
        recs = [rec("c", "A", "q@x.io"), rec("a", "A", "q@x.io"), rec("b", "A", "q@x.io")]
        self.assertEqual(find_duplicates(recs), [("a", "b"), ("a", "c"), ("b", "c")])

    def test_empty(self):
        self.assertEqual(find_duplicates([]), [])


class Stretch(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("STRETCH"), "set STRETCH=1")
    def test_case_and_plus_tag_are_ignored(self):
        recs = [rec("a", "Ana Silva", "Ana@X.io"), rec("b", "Ana Silva", "ana+news@x.io")]
        self.assertEqual(find_duplicates(recs), [("a", "b")])

    @unittest.skipUnless(os.environ.get("STRETCH"), "set STRETCH=1")
    def test_shared_mailbox_does_not_link_different_people(self):
        recs = [rec("a", "Ana Silva", "info@x.io"), rec("b", "Ben Cole", "info@x.io")]
        self.assertEqual(find_duplicates(recs), [])

    @unittest.skipUnless(os.environ.get("STRETCH"), "set STRETCH=1")
    def test_name_order_does_not_matter_when_email_matches(self):
        recs = [rec("a", "Silva, Ana", "INFO@x.io"), rec("b", "Ana Silva", "info@x.io")]
        self.assertEqual(find_duplicates(recs), [("a", "b")])


if __name__ == "__main__":
    unittest.main()
