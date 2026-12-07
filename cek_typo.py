import re, sys

KATA_TIDAK_BAKU = {
    "analisa": "analisis",
    "aktifitas": "aktivitas",
    "sistim": "sistem",
    "tehnik": "teknik",
    "resiko": "risiko",
    "praktek": "praktik",
    "efektifitas": "efektivitas",
    "metoda": "metode",
    "ijin": "izin",
    "kwalitas": "kualitas",
    "obyek": "objek",
    "subyek": "subjek",
    "di buat": "dibuat",
    "di lakukan": "dilakukan",
    "di gunakan": "digunakan",
    "di rancang": "dirancang",
    "di uji": "diuji",
    "di simpan": "disimpan",
    "di tampilkan": "ditampilkan",
    "di kelola": "dikelola"
}

def periksa_file(nama_file):
    with open(nama_file, "r", encoding="utf-8") as f:
        baris_list = f.readlines()

    temuan = 0
    for no, baris in enumerate(baris_list, start=1):
        if baris.strip().startswith("|") and "---" in baris:
            continue
        teks_kecil = baris.lower()
        for salah, benar in KATA_TIDAK_BAKU.items():
            if re.search(r"\b" + re.escape(salah) + r"\b", teks_kecil):
                print(f"[Baris {no}] Kata tidak baku '{salah}' -> gunakan '{benar}'")
                temuan += 1
        if "  " in baris.strip():
            print(f"[Baris {no}] Terdeteksi spasi ganda")
            temuan += 1
        if re.search(r"\s+[.,;:]", baris):
            print(f"[Baris {no}] Terdeteksi spasi sebelum tanda baca")
            temuan += 1

    if temuan == 0:
        print(f"OK: 0 salah ketik dan 0 kata tidak baku pada {nama_file}.")
    else:
        print(f"Total temuan yang perlu diperbaiki: {temuan}")

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "Artikel_UMKM_Promo_Raden_Adi.md"
    periksa_file(target)
