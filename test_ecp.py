def validasi_jumlah_tiket(jumlah):
    """
    Memvalidasi jumlah tiket yang ingin dipesan.

    Rules:
    - Harus bertipe int (bukan float, string, None, dsb.)
    - Nilai harus berada dalam rentang 1 s.d. 10 (inklusif)

    Returns:
        str  - pesan sukses jika valid
    Raises:
        TypeError   - jika tipe data bukan int
        ValueError  - jika nilai di luar rentang 1-10
    """
    if not isinstance(jumlah, int) or isinstance(jumlah, bool):
        raise TypeError(f"Tipe data tidak valid: {type(jumlah).__name__}. Harap masukkan bilangan bulat.")
    if jumlah < 1:
        raise ValueError(f"Jumlah tiket tidak valid: {jumlah}. Nilai harus >= 1.")
    if jumlah > 10:
        raise ValueError(f"Jumlah tiket tidak valid: {jumlah}. Nilai harus <= 10.")
    return f"Pemesanan {jumlah} tiket berhasil dikonfirmasi."

class HasilUji:
    PASS = "PASS"
    FAIL = "FAIL"

def jalankan_uji(test_id, deskripsi, input_data, ekspektasi_tipe, ekspektasi_nilai, partisi):
    """
    Menjalankan satu test case ECP.

    Args:
        test_id         : ID kasus uji (ecp1, ecp2, ...)
        deskripsi       : Deskripsi singkat kasus uji
        input_data      : Nilai input yang diuji
        ekspektasi_tipe : "valid" atau "error"
        ekspektasi_nilai: String yang diharapkan muncul di output/pesan error
        partisi         : Nama kelompok partisi
    """
    try:
        aktual = validasi_jumlah_tiket(input_data)
        tipe_aktual = "valid"
        pesan_aktual = aktual
    except (TypeError, ValueError) as e:
        tipe_aktual = "error"
        pesan_aktual = str(e)
    except Exception as e:
        tipe_aktual = "error"
        pesan_aktual = f"Exception tak terduga: {e}"

    # Evaluasi status
    if tipe_aktual == ekspektasi_tipe:
        status = HasilUji.PASS
    else:
        status = HasilUji.FAIL

    return {
        "id"       : test_id,
        "deskripsi": deskripsi,
        "input"    : repr(input_data),
        "ekspektasi": ekspektasi_tipe.upper(),
        "aktual"   : tipe_aktual.upper(),
        "pesan"    : pesan_aktual,
        "status"   : status,
        "partisi"  : partisi,
    }

KASUS_UJI = [
    # ── Partisi Valid (1–10) ──────────────────────────────────
    ("ecp1",  "Nilai tengah partisi valid",          2,     "valid", "",  "Valid (1–10)"),
    ("ecp2",  "Nilai tengah partisi valid",          5,     "valid", "",  "Valid (1–10)"),
    ("ecp3",  "Nilai tengah partisi valid",          8,     "valid", "",  "Valid (1–10)"),
    ("ecp4",  "Batas bawah partisi valid",           1,     "valid", "",  "Valid - Batas bawah (1)"),
    ("ecp5",  "Batas atas partisi valid",            10,    "valid", "",  "Valid - Batas atas (10)"),
    ("ecp15", "Nilai tengah lain partisi valid",     3,     "valid", "",  "Valid (1–10)"),
    ("ecp16", "Nilai tengah lain partisi valid",     7,     "valid", "",  "Valid (1–10)"),
    ("ecp21", "Konfirmasi batas atas",               10,    "valid", "",  "Valid - Batas atas (10)"),

    # ── Partisi Invalid: Nilai Nol ────────────────────────────
    ("ecp6",  "Batas bawah invalid (nol)",           0,     "error", "Nilai harus >= 1", "Invalid - Nilai nol (0)"),

    # ── Partisi Invalid: Nilai Negatif ────────────────────────
    ("ecp7",  "Nilai negatif satu langkah",         -1,     "error", "Nilai harus >= 1", "Invalid - Nilai negatif"),
    ("ecp8",  "Nilai negatif tengah",               -5,     "error", "Nilai harus >= 1", "Invalid - Nilai negatif"),
    ("ecp17", "Nilai negatif ekstrem",             -100,    "error", "Nilai harus >= 1", "Invalid - Nilai negatif ekstrem"),

    # ── Partisi Invalid: Melebihi Batas ──────────────────────
    ("ecp9",  "Satu di atas batas",                 11,    "error", "Nilai harus <= 10", "Invalid - Melebihi batas"),
    ("ecp10", "Jauh di atas batas",                100,    "error", "Nilai harus <= 10", "Invalid - Melebihi batas"),
    ("ecp18", "Nilai sangat besar",                999,    "error", "Nilai harus <= 10", "Invalid - Melebihi batas ekstrem"),

    # ── Partisi Invalid: Tipe Data Salah ─────────────────────
    ("ecp11", "Tipe string teks",                 "abc",   "error", "Tipe data tidak valid", "Invalid - Tipe data string"),
    ("ecp12", "Tipe string karakter khusus",      "!@#",   "error", "Tipe data tidak valid", "Invalid - Tipe data string"),
    ("ecp13", "Tipe None",                         None,   "error", "Tipe data tidak valid", "Invalid - Tipe data None"),
    ("ecp14", "Tipe float",                         1.5,   "error", "Tipe data tidak valid", "Invalid - Tipe data float"),
    ("ecp19", "Tipe string kosong",                  "",   "error", "Tipe data tidak valid", "Invalid - Input kosong"),
    ("ecp20", "Tipe string spasi",                  " ",   "error", "Tipe data tidak valid", "Invalid - Input spasi"),
]

def cetak_header():
    lebar = 100
    print("=" * lebar)
    print("  LAPORAN PENGUJIAN — EQUIVALENCE CLASS PARTITIONING (ECP)")
    print("  Sistem Validasi Jumlah Tiket Bioskop")
    print("  UKPL IF-E | Millatina Hasya Sanendita | 123230191")
    print("=" * lebar)


def cetak_tabel(hasil_semua):
    col = {"id": 6, "input": 10, "ekspektasi": 12, "aktual": 12, "status": 6, "partisi": 30, "pesan": 42}

    header = (
        f"{'ID':<{col['id']}} │ "
        f"{'Input':<{col['input']}} │ "
        f"{'Ekspektasi':<{col['ekspektasi']}} │ "
        f"{'Aktual':<{col['aktual']}} │ "
        f"{'Status':<{col['status']}} │ "
        f"{'Partisi':<{col['partisi']}} │ "
        f"{'Pesan Aktual':<{col['pesan']}}"
    )
    garis = "─" * len(header)

    print(f"\n{garis}")
    print(header)
    print(garis)

    for h in hasil_semua:
        status_tag = f"[{h['status']}]"
        baris = (
            f"{h['id']:<{col['id']}} │ "
            f"{h['input']:<{col['input']}} │ "
            f"{h['ekspektasi']:<{col['ekspektasi']}} │ "
            f"{h['aktual']:<{col['aktual']}} │ "
            f"{status_tag:<{col['status']}} │ "
            f"{h['partisi']:<{col['partisi']}} │ "
            f"{h['pesan'][:col['pesan']]:<{col['pesan']}}"
        )
        print(baris)

    print(garis)


def cetak_rekap(hasil_semua):
    total = len(hasil_semua)
    lulus = sum(1 for h in hasil_semua if h["status"] == HasilUji.PASS)
    gagal = total - lulus
    pct   = (lulus / total * 100) if total else 0

    print(f"\n{'─'*50}")
    print(f"  REKAP HASIL")
    print(f"{'─'*50}")
    print(f"  Total kasus uji : {total}")
    print(f"  PASS            : {lulus}")
    print(f"  FAIL            : {gagal}")
    print(f"  Tingkat sukses  : {pct:.1f}%")
    print(f"{'─'*50}")

    if gagal > 0:
        print(f"\n  ⚠  Kasus uji yang GAGAL:")
        for h in hasil_semua:
            if h["status"] == HasilUji.FAIL:
                print(f"     • {h['id']} | Input: {h['input']} | {h['partisi']}")
    else:
        print("\n  ✓  Semua kasus uji LULUS.")
    print()


def main():
    cetak_header()

    hasil_semua = []
    for kasus in KASUS_UJI:
        hasil = jalankan_uji(*kasus)
        hasil_semua.append(hasil)

    # Urutkan berdasarkan nomor ID agar tampil berurutan
    def sort_key(h):
        nomor = h["id"].replace("ecp", "")
        return int(nomor) if nomor.isdigit() else 99
    hasil_semua.sort(key=sort_key)

    cetak_tabel(hasil_semua)
    cetak_rekap(hasil_semua)


if __name__ == "__main__":
    main()
