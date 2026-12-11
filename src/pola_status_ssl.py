from datetime import datetime, timezone


def hitung_sisa_hari_ssl(tanggal_kedaluwarsa_iso: str, sekarang: datetime | None = None) -> int:
    acuan = sekarang or datetime.now(timezone.utc)
    if acuan.tzinfo is None:
        acuan = acuan.replace(tzinfo=timezone.utc)
    target = datetime.fromisoformat(tanggal_kedaluwarsa_iso.replace("Z", "+00:00"))
    if target.tzinfo is None:
        target = target.replace(tzinfo=timezone.utc)
    return int((target - acuan).total_seconds() // 86400)


def terjemahkan_status_sertifikat(sisa_hari: int) -> dict[str, str]:
    if sisa_hari < 0:
        return {"status": "Kedaluwarsa", "tindakan": "Perbarui sertifikat segera"}
    if sisa_hari <= 30:
        return {"status": "Perlu Perpanjang", "tindakan": "Jadwalkan pembaruan certbot"}
    return {"status": "Aman", "tindakan": "Pantau berkala"}
