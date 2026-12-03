import sys
from pathlib import Path
import unittest

# Them thu muc src vao duong dan import
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):

    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(8.0, 6.0), 7.0)

    def test_xep_loai_gioi(self):
        self.assertEqual(xep_loai(8.0), "Gioi")

    def test_xep_loai_kha(self):
        self.assertEqual(xep_loai(6.5), "Kha")

    def test_xep_loai_trung_binh(self):
        self.assertEqual(xep_loai(5.0), "Trung binh")

    def test_xep_loai_yeu(self):
        self.assertEqual(xep_loai(4.9), "Yeu")


if __name__ == "__main__":
    unittest.main()
