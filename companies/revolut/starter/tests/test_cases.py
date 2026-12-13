import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from cases import Desk, CaseError, MAX_ACTIVE


def desk(*ids):
    d = Desk()
    for i in ids:
        d.open_case(i)
    return d


class Baseline(unittest.TestCase):
    def test_new_case_is_submitted(self):
        self.assertEqual(desk("c1").state["c1"], "submitted")

    def test_assign_then_approve(self):
        d = desk("c1"); d.assign("c1", "ann"); d.decide("c1", "ann", "approve")
        self.assertEqual(d.state["c1"], "approved")
        self.assertEqual(d.load("ann"), 0)

    def test_reviewer_cap(self):
        d = desk("c1", "c2", "c3")
        d.assign("c1", "ann"); d.assign("c2", "ann")
        with self.assertRaises(CaseError):
            d.assign("c3", "ann")
        self.assertEqual((MAX_ACTIVE, d.state["c3"]), (2, "submitted"))

    def test_only_the_assigned_reviewer_can_decide(self):
        d = desk("c1"); d.assign("c1", "ann")
        with self.assertRaises(CaseError):
            d.decide("c1", "bob", "approve")
        self.assertEqual(d.state["c1"], "in_review")

    def test_final_states_do_not_move(self):
        d = desk("c1"); d.assign("c1", "ann"); d.decide("c1", "ann", "reject")
        with self.assertRaises(CaseError):
            d.assign("c1", "ann")
        with self.assertRaises(CaseError):
            d.resubmit("c1")

    def test_request_info_then_resubmit_frees_the_reviewer(self):
        d = desk("c1"); d.assign("c1", "ann"); d.decide("c1", "ann", "request_info")
        self.assertEqual((d.state["c1"], d.load("ann")), ("needs_info", 0))
        d.resubmit("c1")
        self.assertEqual(d.state["c1"], "submitted")

    def test_unknown_case_and_decision(self):
        d = desk("c1"); d.assign("c1", "ann")
        with self.assertRaises(CaseError):
            d.assign("nope", "ann")
        with self.assertRaises(CaseError):
            d.decide("c1", "ann", "maybe")


@unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_retried_decision_with_same_key_applies_once(self):
        d = desk("c1"); d.assign("c1", "ann")
        d.decide("c1", "ann", "approve", key="k1")
        d.decide("c1", "ann", "approve", key="k1")  # the client retried after a timeout
        self.assertEqual(d.state["c1"], "approved")
        self.assertEqual(len([e for e in d.log if e[2] == "approved"]), 1)

    def test_same_key_with_a_different_decision_is_an_error(self):
        d = desk("c1"); d.assign("c1", "ann")
        d.decide("c1", "ann", "approve", key="k1")
        with self.assertRaises(CaseError):
            d.decide("c1", "ann", "reject", key="k1")

    def test_a_new_key_on_a_decided_case_is_still_an_error(self):
        d = desk("c1"); d.assign("c1", "ann")
        d.decide("c1", "ann", "approve", key="k1")
        with self.assertRaises(CaseError):
            d.decide("c1", "ann", "approve", key="k2")

    def test_batch_assign_is_atomic(self):
        d = desk("c1", "c2", "c3")
        with self.assertRaises(CaseError):
            d.batch_assign([("c1", "ann"), ("c2", "ann"), ("c3", "ann")])  # the third exceeds the cap
        self.assertEqual([d.state[c] for c in ("c1", "c2", "c3")], ["submitted"] * 3)
        self.assertEqual(d.log, [])

    def test_batch_assign_success(self):
        d = desk("c1", "c2", "c3")
        d.batch_assign([("c1", "ann"), ("c2", "ann"), ("c3", "bob")])
        self.assertEqual((d.load("ann"), d.load("bob")), (2, 1))


if __name__ == "__main__":
    unittest.main()
