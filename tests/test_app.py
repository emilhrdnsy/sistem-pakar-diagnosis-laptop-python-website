"""Pengujian halaman web dengan test client Flask."""
import unittest

from app import app


class TestApp(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_halaman_terbuka(self):
        for url in ["/", "/konsultasi", "/basis-pengetahuan"]:
            self.assertEqual(self.client.get(url).status_code, 200, url)

    def test_hasil_studi_kasus(self):
        data = {"E1": "0.6", "E2": "1.0", "E3": "0.8", "E4": "0.2", "E5": "0.4"}
        r = self.client.post("/hasil", data=data)
        teks = r.get_data(as_text=True)
        self.assertEqual(r.status_code, 200)
        self.assertIn("Kerusakan motherboard", teks)
        self.assertIn("CF 0.56", teks)
        self.assertLess(teks.index("Kerusakan motherboard"), teks.index("Adaptor rusak"))

    def test_masukan_tidak_valid_aman(self):
        r = self.client.post("/hasil", data={"E1": "abc", "E2": "9"})
        self.assertEqual(r.status_code, 200)


if __name__ == "__main__":
    unittest.main()
