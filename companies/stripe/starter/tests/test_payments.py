import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from payments import Payments  # noqa: E402


class Baseline(unittest.TestCase):
    def test_charge_and_partial_refund(self):
        p = Payments()
        cid = p.charge("k1", 1000)
        self.assertEqual(p.refund(cid, 400), 600)

    def test_refund_cannot_exceed_charge(self):
        p = Payments()
        cid = p.charge("k1", 1000)
        p.refund(cid, 700)
        with self.assertRaises(ValueError):
            p.refund(cid, 400)

    def test_amount_must_be_positive_integer(self):
        p = Payments()
        for bad in (0, -5, 10.5):
            with self.assertRaises(ValueError):
                p.charge("k", bad)


@unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_same_key_same_charge(self):
        p = Payments()
        self.assertEqual(p.charge("k1", 500), p.charge("k1", 500))
        self.assertEqual(len(p.charges), 1)

    def test_same_key_different_body_is_an_error(self):
        p = Payments()
        p.charge("k1", 500)
        with self.assertRaises(ValueError):
            p.charge("k1", 900)

    def test_webhook_signature(self):
        from payments import verify_signature
        body, secret = b'{"id":"evt_1"}', b"whsec_test"
        import hashlib
        import hmac
        good = hmac.new(secret, body, hashlib.sha256).hexdigest()
        self.assertTrue(verify_signature(body, good, secret))
        self.assertFalse(verify_signature(body, "0" * 64, secret))


if __name__ == "__main__":
    unittest.main()
