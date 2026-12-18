# test_engine.py
import unittest
from engine import (combine, forward_chaining,
                    backward_chaining)


class TestEngine(unittest.TestCase):
    def test_kombinasi(self):
        self.assertAlmostEqual(combine(0.6, 0.5), 0.80)
        self.assertAlmostEqual(combine(-0.6, -0.5), -0.80)
        self.assertAlmostEqual(combine(0.9, -0.3),
                               0.6 / 0.7)

    def test_studi_kasus_bab4(self):
        fakta = {"E1": 0.6, "E2": 1.0, "E3": 0.8,
                 "E4": 0.2, "E5": 0.4}
        hasil, _ = forward_chaining(fakta)
        self.assertAlmostEqual(hasil["H3"], 0.56)
        self.assertAlmostEqual(hasil["H1"], 0.40)
        self.assertAlmostEqual(hasil["H2"], 0.32)

    def test_latihan4_bab4(self):
        fakta = {"E1": 0.8, "E2": 1.0, "E3": 0.0,
                 "E4": 0.8, "E5": 0.6}
        hasil, _ = forward_chaining(fakta)
        self.assertAlmostEqual(hasil["H1"], 0.784)
        self.assertAlmostEqual(hasil["H2"], 0.64)
        self.assertNotIn("H3", hasil)

    def test_backward_sama_dengan_forward(self):
        fakta = {"E1": 0.6, "E2": 1.0, "E3": 0.8,
                 "E4": 0.2, "E5": 0.4}
        hasil, _ = forward_chaining(fakta)
        for h in hasil:
            self.assertAlmostEqual(
                backward_chaining(h, fakta), hasil[h])


if __name__ == "__main__":
    unittest.main()
