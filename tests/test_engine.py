"""Pengujian inference engine (nilai harapan dari Bab IV)."""
import unittest

from sistem_pakar.engine import (backward_chaining, combine,
                                 forward_chaining, istilah)
from sistem_pakar.knowledge_base import muat_knowledge_base

KB = muat_knowledge_base()
RULES = KB["aturan"]
STUDI_KASUS = {"E1": 0.6, "E2": 1.0, "E3": 0.8, "E4": 0.2, "E5": 0.4}


class TestEngine(unittest.TestCase):
    def test_kombinasi(self):
        self.assertAlmostEqual(combine(0.6, 0.5), 0.80)
        self.assertAlmostEqual(combine(-0.6, -0.5), -0.80)
        self.assertAlmostEqual(combine(0.9, -0.3), 0.6 / 0.7)

    def test_studi_kasus_bab4(self):
        hasil, _ = forward_chaining(STUDI_KASUS, RULES)
        self.assertAlmostEqual(hasil["H3"], 0.56)
        self.assertAlmostEqual(hasil["H1"], 0.40)
        self.assertAlmostEqual(hasil["H2"], 0.32)

    def test_backward_sama_dengan_forward(self):
        hasil, _ = forward_chaining(STUDI_KASUS, RULES)
        for h, cf in hasil.items():
            self.assertAlmostEqual(backward_chaining(h, STUDI_KASUS, RULES), cf)

    def test_istilah(self):
        self.assertEqual(istilah(0.56), "Kemungkinan besar")
        self.assertEqual(istilah(0.1), "Tidak tahu")
        self.assertEqual(istilah(-0.8), "Hampir pasti tidak")


if __name__ == "__main__":
    unittest.main()
