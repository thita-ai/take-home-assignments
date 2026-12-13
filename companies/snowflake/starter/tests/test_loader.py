import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from loader import load, summarize, LoadAborted

SCHEMA = [("id", "int"), ("name", "str"), ("price", "float")]


class Baseline(unittest.TestCase):
    def test_loads_typed_rows(self):
        good, rejects = load(["1,bolt,0.5", "2,nut,0.25"], SCHEMA)
        self.assertEqual(good, [{"id": 1, "name": "bolt", "price": 0.5}, {"id": 2, "name": "nut", "price": 0.25}])
        self.assertEqual(rejects, [])

    def test_rejects_wrong_field_count_with_line_number(self):
        good, rejects = load(["1,bolt,0.5", "2,nut"], SCHEMA)
        self.assertEqual(len(good), 1)
        self.assertEqual(rejects[0][0], 2)

    def test_rejects_bad_number(self):
        good, rejects = load(["x,bolt,0.5"], SCHEMA)
        self.assertEqual((good, rejects[0][0]), ([], 1))

    def test_empty_input(self):
        self.assertEqual(load([], SCHEMA), ([], []))


@unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_quoted_field_with_comma(self):
        good, rejects = load(['1,"bolt, steel",0.5'], SCHEMA)
        self.assertEqual(good[0]["name"], "bolt, steel")
        self.assertEqual(rejects, [])

    def test_aborts_after_error_limit(self):
        with self.assertRaises(LoadAborted):
            load(["x,a,1", "y,b,2", "z,c,3"], SCHEMA, on_error_limit=2)

    def test_summary(self):
        good, rejects = load(["1,bolt,0.5", "2,nut"], SCHEMA)
        self.assertEqual(summarize(good, rejects), "1 loaded, 1 rejected (line 2)")


if __name__ == "__main__":
    unittest.main()
