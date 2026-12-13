import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from regroup import BadLine, regroup  # noqa: E402

STRETCH = os.environ.get("STRETCH")

SAMPLE = """# notes
[wifi] low: logging tweak
[camera] high: crash on launch
[wifi] high: drops after sleep

[camera] low: icon update
[camera] high: green tint
"""


class Basics(unittest.TestCase):
    def test_groups_alphabetical_and_sorted_by_severity(self):
        want = "## camera\n- high: crash on launch\n- high: green tint\n- low: icon update\n## wifi\n- high: drops after sleep\n- low: logging tweak\n"
        self.assertEqual(regroup(SAMPLE), want)

    def test_empty_input(self):
        self.assertEqual(regroup("# nothing\n\n"), "")

    def test_bad_line_names_its_number(self):
        with self.assertRaises(BadLine) as cm:
            regroup("[a] high: ok\nnonsense\n")
        self.assertIn("line 2", str(cm.exception))


class Stretch(unittest.TestCase):
    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_critical_severity_comes_first(self):
        out = regroup("[a] low: x\n[a] critical: y\n")
        self.assertEqual(out, "## a\n- critical: y\n- low: x\n")

    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_duplicate_messages_collapse_with_count(self):
        out = regroup("[a] high: same\n[a] high: same\n")
        self.assertEqual(out, "## a\n- high: same (x2)\n")

    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_component_order_is_case_insensitive(self):
        out = regroup("[b] low: 1\n[Alpha] low: 2\n")
        self.assertTrue(out.index("Alpha") < out.index("## b"))


if __name__ == "__main__":
    unittest.main()
