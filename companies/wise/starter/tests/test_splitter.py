import os, sys, unittest
from decimal import Decimal as D
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from splitter import Group

STRETCH = os.environ.get("STRETCH")


class Baseline(unittest.TestCase):
    def setUp(self):
        self.g = Group(["ana", "ben", "cy"])

    def test_even_split_of_a_divisible_amount(self):
        self.assertEqual(self.g.add_expense("ana", "10.00", ["ana", "ben"]), {"ana": D("5.00"), "ben": D("5.00")})

    def test_unknown_member_records_nothing(self):
        with self.assertRaises(KeyError):
            self.g.add_expense("ana", "10.00", ["ana", "zed"])
        self.assertEqual(self.g.entries, [])

    def test_expense_is_journaled(self):
        self.g.add_expense("ben", "9.00", ["ana", "ben", "cy"])
        self.assertEqual(len(self.g.entries), 1)
        self.assertEqual(self.g.entries[0][0], "expense")


@unittest.skipUnless(STRETCH, "needs your work: STRETCH=1 make test")
class Requirements(unittest.TestCase):
    def setUp(self):
        self.g = Group(["ana", "ben", "cy"])

    def test_shares_sum_exactly_to_the_amount(self):
        shares = self.g.add_expense("ana", "10.00", ["ana", "ben", "cy"])
        self.assertEqual(sum(shares.values()), D("10.00"))

    def test_leftover_cents_go_to_earlier_participants_in_listed_order(self):
        shares = self.g.add_expense("ana", "10.00", ["ana", "ben", "cy"])
        self.assertEqual(shares, {"ana": D("3.34"), "ben": D("3.33"), "cy": D("3.33")})

    def test_weights(self):
        shares = self.g.add_expense("ana", "10.00", ["ana", "ben"], weights=[3, 1])
        self.assertEqual(shares, {"ana": D("7.50"), "ben": D("2.50")})

    def test_weighted_shares_still_sum_exactly(self):
        shares = self.g.add_expense("ana", "0.05", ["ana", "ben", "cy"], weights=[1, 1, 1])
        self.assertEqual(sum(shares.values()), D("0.05"))

    def test_balances_sum_to_zero(self):
        self.g.add_expense("ana", "10.00", ["ana", "ben", "cy"])
        self.g.add_expense("ben", "4.00", ["ana", "ben"])
        bal = self.g.balances()
        self.assertEqual(sum(bal.values()), D("0.00"))
        self.assertEqual(bal["ana"], D("10.00") - D("3.34") - D("2.00"))

    def test_settle_up_zeroes_everyone(self):
        self.g.add_expense("ana", "10.00", ["ana", "ben", "cy"])
        self.g.add_expense("ben", "4.00", ["ana", "ben"])
        bal = self.g.balances()
        for src, dst, amt in self.g.settle_up():
            bal[src] += amt
            bal[dst] -= amt
        self.assertTrue(all(v == 0 for v in bal.values()))


@unittest.skipUnless(STRETCH, "needs your work: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_settle_up_uses_at_most_n_minus_one_transfers(self):
        g = Group(["a", "b", "c", "d"])
        g.add_expense("a", "40.00", ["a", "b", "c", "d"])
        g.add_expense("b", "20.00", ["a", "b", "c", "d"])
        self.assertLessEqual(len(g.settle_up()), 3)

    def test_reference_makes_expense_idempotent(self):
        g = Group(["a", "b"])
        g.add_expense("a", "10.00", ["a", "b"], reference="r1")
        g.add_expense("a", "10.00", ["a", "b"], reference="r1")
        self.assertEqual(len(g.entries), 1)

    def test_refund_entry_reverses_an_expense(self):
        g = Group(["a", "b"])
        g.add_expense("a", "10.00", ["a", "b"], reference="r1")
        g.refund("r1")
        self.assertTrue(all(v == 0 for v in g.balances().values()))


if __name__ == "__main__":
    unittest.main()
