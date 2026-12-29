import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import unittest
from podtap.core import PodTapEngine

class PodTapTests(unittest.TestCase):
    def test_wildcard_blocked(self):
        for o in ("*.github.io", "*.pages.dev", "*"):
            self.assertEqual(PodTapEngine().validate_miniapp({"app_id": "m1", "allowed_origins": [o]})[0], 422)
    def test_custodial_blocked(self):
        self.assertEqual(PodTapEngine().checkout_intent({"protocol": "portone-v2", "merchant_id": "m1", "amount": 1000, "custody": "platform"})[0], 403)
    def test_non_custodial_intent(self):
        st, d = PodTapEngine().checkout_intent({"protocol": "x402-v2", "merchant_id": "m1", "amount": 1.5, "currency": "USD"})
        self.assertEqual(st, 200); self.assertTrue(d["intent"]["jcsPayloadDigest"].startswith("sha256:"))
