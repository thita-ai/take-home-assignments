import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from substitute import pick_substitute  # noqa: E402


def item(sku, category="milk", brand="b", price=3.0, in_stock=True, tags=()):
    return {"sku": sku, "name": sku, "category": category, "brand": brand, "price": price, "in_stock": in_stock, "tags": set(tags)}


WANTED = item("w", price=3.0, in_stock=False)


class Baseline(unittest.TestCase):
    def test_closest_price_in_category(self):
        cat = [WANTED, item("a", price=2.0), item("b", price=3.2), item("c", category="eggs", price=3.0)]
        self.assertEqual(pick_substitute(WANTED, cat)["sku"], "b")

    def test_skips_out_of_stock(self):
        cat = [WANTED, item("a", price=3.0, in_stock=False), item("b", price=9.0)]
        self.assertEqual(pick_substitute(WANTED, cat)["sku"], "b")

    def test_none_when_nothing_fits(self):
        self.assertIsNone(pick_substitute(WANTED, [WANTED, item("c", category="eggs")]))

    def test_tie_goes_to_lower_sku(self):
        cat = [item("z", price=2.0), item("m", price=4.0)]
        self.assertEqual(pick_substitute(WANTED, cat)["sku"], "m")


class Stretch(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("STRETCH"), "set STRETCH=1")
    def test_dietary_tags_are_kept(self):
        wanted = item("w", price=3.0, in_stock=False, tags={"vegan"})
        cat = [item("a", price=3.0), item("b", price=6.0, tags={"vegan"})]
        self.assertEqual(pick_substitute(wanted, cat)["sku"], "b")

    @unittest.skipUnless(os.environ.get("STRETCH"), "set STRETCH=1")
    def test_same_brand_preferred_when_price_close(self):
        wanted = item("w", price=3.0, in_stock=False, brand="acme")
        cat = [item("a", price=3.0, brand="other"), item("b", price=3.4, brand="acme")]
        self.assertEqual(pick_substitute(wanted, cat)["sku"], "b")


if __name__ == "__main__":
    unittest.main()
