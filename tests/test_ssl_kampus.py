from datetime import datetime, timezone
from pathlib import Path
import tempfile
import unittest

from src.cek_domain import ekspor_laporan_csv, evaluasi_daftar_domain
from src.pola_status_ssl import hitung_sisa_hari_ssl, terjemahkan_status_sertifikat


class TestSslKampus(unittest.TestCase):
    def test_status_kedaluwarsa_dan_perpanjang(self) -> None:
        self.assertEqual(terjemahkan_status_sertifikat(-2)["status"], "Kedaluwarsa")
        self.assertEqual(terjemahkan_status_sertifikat(14)["status"], "Perlu Perpanjang")
        self.assertEqual(terjemahkan_status_sertifikat(90)["status"], "Aman")

    def test_hitung_sisa_hari_dari_iso(self) -> None:
        kini = datetime(2026, 12, 11, 0, 0, tzinfo=timezone.utc)
        self.assertEqual(hitung_sisa_hari_ssl("2026-12-21T00:00:00Z", kini), 10)
        self.assertEqual(terjemahkan_status_sertifikat(0)["status"], "Perlu Perpanjang")

    def test_evaluasi_dan_ekspor_csv(self) -> None:
        data = [{"domain": "siakad.kampus.ac.id", "expired_at": "2030-01-01T00:00:00Z"}]
        hasil = evaluasi_daftar_domain(data)
        self.assertEqual(hasil[0]["status"], "Aman")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "laporan.csv"
            ekspor_laporan_csv(out, hasil)
            self.assertIn("siakad.kampus.ac.id", out.read_text(encoding="utf-8"))
