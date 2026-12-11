import csv
from pathlib import Path
from src.pola_status_ssl import hitung_sisa_hari_ssl, terjemahkan_status_sertifikat


def evaluasi_daftar_domain(daftar: list[dict[str, str]]) -> list[dict[str, object]]:
    hasil: list[dict[str, object]] = []
    for item in daftar:
        sisa = hitung_sisa_hari_ssl(item["expired_at"])
        info = terjemahkan_status_sertifikat(sisa)
        hasil.append({
            "domain": item["domain"],
            "sisa_hari": sisa,
            "status": info["status"],
            "tindakan": info["tindakan"],
        })
    return hasil


def ekspor_laporan_csv(jalur: Path, baris: list[dict[str, object]]) -> None:
    with jalur.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["domain", "sisa_hari", "status", "tindakan"])
        writer.writeheader()
        writer.writerows(baris)
