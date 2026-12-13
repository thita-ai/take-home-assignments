import os, sys, unittest, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from dispatch import Order, Courier, assign, total_distance


def world(seed, n_orders, n_couriers):
    r = random.Random(seed)
    orders = [Order(f"o{i}", r.randint(0, 20), r.randint(0, 20), i) for i in range(n_orders)]
    couriers = [Courier(f"c{i}", r.randint(0, 20), r.randint(0, 20)) for i in range(n_couriers)]
    return orders, couriers


class Validity(unittest.TestCase):
    def test_no_courier_used_twice(self):
        for seed in range(20):
            o, c = world(seed, 6, 4)
            a = assign(o, c)
            self.assertEqual(len(set(a.values())), len(a))

    def test_assigns_as_many_as_possible(self):
        o, c = world(1, 3, 5)
        self.assertEqual(len(assign(o, c)), 3)
        o, c = world(2, 5, 3)
        self.assertEqual(len(assign(o, c)), 3)

    def test_unknown_ids_never_returned(self):
        o, c = world(3, 4, 4)
        a = assign(o, c)
        self.assertTrue(set(a) <= {x.id for x in o})
        self.assertTrue(set(a.values()) <= {x.id for x in c})

    def test_empty_inputs(self):
        self.assertEqual(assign([], []), {})


class Quality(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
    def test_nearest_courier_for_single_order(self):
        o = [Order("o1", 0, 0)]
        c = [Courier("far", 9, 9), Courier("near", 1, 0)]
        self.assertEqual(assign(o, c), {"o1": "near"})

    @unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
    def test_beats_first_free_courier_on_average(self):
        better = 0
        for seed in range(30):
            o, c = world(seed, 5, 5)
            fifo = {x.id: y.id for x, y in zip(sorted(o, key=lambda z: z.created_at), c)}
            if total_distance(o, c, assign(o, c)) < total_distance(o, c, fifo):
                better += 1
        self.assertGreaterEqual(better, 25)


if __name__ == "__main__":
    unittest.main()
