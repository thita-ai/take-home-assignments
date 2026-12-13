import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from blocks import Block, find, to_markdown, move


def page():
    return Block("p", "page", children=[
        Block("h", "heading", "Plan"),
        Block("a", "text", "outline", children=[Block("a1", "todo", "draft", checked=True)]),
        Block("b", "todo", "ship"),
    ])


class Baseline(unittest.TestCase):
    def test_find(self):
        self.assertEqual(find(page(), "a1").text, "draft")
        self.assertIsNone(find(page(), "zzz"))

    def test_markdown(self):
        self.assertEqual(to_markdown(page()), "# Plan\n- outline\n  - [x] draft\n- [ ] ship")

    def test_empty_page(self):
        self.assertEqual(to_markdown(Block("p", "page")), "")


@unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_move_between_parents(self):
        p = page()
        move(p, "b", "a", 0)
        self.assertEqual([c.id for c in find(p, "a").children], ["b", "a1"])
        self.assertEqual([c.id for c in p.children], ["h", "a"])

    def test_move_into_own_descendant_is_rejected(self):
        p = page()
        with self.assertRaises(ValueError):
            move(p, "a", "a1", 0)
        self.assertEqual([c.id for c in p.children], ["h", "a", "b"])


if __name__ == "__main__":
    unittest.main()
