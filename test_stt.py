class State:
    IDLE               = "idle"
    PILIH_KURSI        = "pilih_kursi"
    KONFIRMASI         = "konfirmasi"
    PEMBAYARAN_SUKSES  = "pembayaran_sukses"
    TIKET_TERBIT       = "tiket_terbit"
    PEMBAYARAN_GAGAL   = "pembayaran_gagal"


class Event:
    PILIH_JADWAL  = "pilih_jadwal"
    PILIH_KURSI   = "pilih_kursi"
    BAYAR_SUKSES  = "bayar_sukses"
    BAYAR_GAGAL   = "bayar_gagal"
    CETAK_TIKET   = "cetak_tiket"
    SELESAI       = "selesai"
    COBA_LAGI     = "coba_lagi"
    BATAL         = "batal"
    # Events invalid (tidak sesuai state)
    BAYAR         = "bayar"       # alias untuk uji invalid
    MASUKKAN_PIN  = "masukkan_pin"

TABEL_TRANSISI = {
    State.IDLE: {
        Event.PILIH_JADWAL: State.PILIH_KURSI,
    },
    State.PILIH_KURSI: {
        Event.PILIH_KURSI: State.KONFIRMASI,
    },
    State.KONFIRMASI: {
        Event.BAYAR_SUKSES: State.PEMBAYARAN_SUKSES,
        Event.BAYAR_GAGAL : State.PEMBAYARAN_GAGAL,
        Event.BATAL       : State.IDLE,
    },
    State.PEMBAYARAN_SUKSES: {
        Event.CETAK_TIKET: State.TIKET_TERBIT,
    },
    State.TIKET_TERBIT: {
        Event.SELESAI: State.IDLE,
    },
    State.PEMBAYARAN_GAGAL: {
        Event.COBA_LAGI: State.KONFIRMASI,
        Event.BATAL    : State.IDLE,
    },
}


class MesinPemesananTiket:

    def __init__(self):
        self.state = State.IDLE

    def reset(self, state_awal=None):
        self.state = state_awal if state_awal else State.IDLE

    def kirim_event(self, event):
        """
        Memproses satu event dari state saat ini.

        Returns:
            tuple(state_baru: str, output: str)
        """
        transisi = TABEL_TRANSISI.get(self.state, {})

        if event in transisi:
            state_lama = self.state
            self.state = transisi[event]
            output = self._output_transisi(state_lama, event, self.state)
        else:
            output = (
                f"[DIABAIKAN] Event '{event}' tidak valid "
                f"pada state '{self.state}'. State tidak berubah."
            )

        return self.state, output

    def _output_transisi(self, state_lama, event, state_baru):
        PESAN = {
            (State.IDLE,              Event.PILIH_JADWAL,  State.PILIH_KURSI):       "Jadwal dipilih. Silakan pilih kursi.",
            (State.PILIH_KURSI,       Event.PILIH_KURSI,   State.KONFIRMASI):        "Kursi dipilih. Menampilkan ringkasan pemesanan.",
            (State.KONFIRMASI,        Event.BAYAR_SUKSES,  State.PEMBAYARAN_SUKSES): "Pembayaran berhasil! Memproses tiket.",
            (State.KONFIRMASI,        Event.BAYAR_GAGAL,   State.PEMBAYARAN_GAGAL):  "Pembayaran gagal. Silakan coba lagi atau batalkan.",
            (State.KONFIRMASI,        Event.BATAL,         State.IDLE):              "Pemesanan dibatalkan. Kembali ke halaman awal.",
            (State.PEMBAYARAN_SUKSES, Event.CETAK_TIKET,   State.TIKET_TERBIT):      "Tiket berhasil diterbitkan.",
            (State.TIKET_TERBIT,      Event.SELESAI,       State.IDLE):              "Sesi selesai. Terima kasih telah memesan!",
            (State.PEMBAYARAN_GAGAL,  Event.COBA_LAGI,     State.KONFIRMASI):        "Kembali ke halaman konfirmasi. Silakan coba bayar lagi.",
            (State.PEMBAYARAN_GAGAL,  Event.BATAL,         State.IDLE):              "Pemesanan dibatalkan. Kembali ke halaman awal.",
        }
        return PESAN.get((state_lama, event, state_baru), f"Transisi: {state_lama} → {state_baru}")

mesin = MesinPemesananTiket()

KASUS_UJI_STT = [
    # ── Alur Utama (Happy Path) ───────────────────────────────────────────────────────
    # stt1–stt5: S0 → S1 → S2 → S3 → S4 → S0
    ("stt1",  State.IDLE,              Event.PILIH_JADWAL,  State.PILIH_KURSI,       "Valid"),
    ("stt2",  State.PILIH_KURSI,       Event.PILIH_KURSI,   State.KONFIRMASI,        "Valid"),
    ("stt3",  State.KONFIRMASI,        Event.BAYAR_SUKSES,  State.PEMBAYARAN_SUKSES, "Valid"),
    ("stt4",  State.PEMBAYARAN_SUKSES, Event.CETAK_TIKET,   State.TIKET_TERBIT,      "Valid"),
    ("stt5",  State.TIKET_TERBIT,      Event.SELESAI,       State.IDLE,              "Valid"),

    # ── Alur dengan Pembayaran Gagal lalu Berhasil ────────────────────────────────────
    # stt6–stt11: S0 → S1 → S2 →[gagal]→ S5 →[coba lagi]→ S2 →[sukses]→ S3 → S4
    ("stt6",  State.IDLE,              Event.PILIH_JADWAL,  State.PILIH_KURSI,       "Valid"),
    ("stt7",  State.PILIH_KURSI,       Event.PILIH_KURSI,   State.KONFIRMASI,        "Valid"),
    ("stt8",  State.KONFIRMASI,        Event.BAYAR_GAGAL,   State.PEMBAYARAN_GAGAL,  "Valid"),
    ("stt9",  State.PEMBAYARAN_GAGAL,  Event.COBA_LAGI,     State.KONFIRMASI,        "Valid"),
    ("stt10", State.KONFIRMASI,        Event.BAYAR_SUKSES,  State.PEMBAYARAN_SUKSES, "Valid"),
    ("stt11", State.PEMBAYARAN_SUKSES, Event.CETAK_TIKET,   State.TIKET_TERBIT,      "Valid"),

    # ── Alur Pembatalan ───────────────────────────────────────────────────────────────
    # stt12–stt15: S0 → S1 → S2 →[batal]→ S0 | S5 →[batal]→ S0
    ("stt12", State.IDLE,              Event.PILIH_JADWAL,  State.PILIH_KURSI,       "Valid"),
    ("stt13", State.PILIH_KURSI,       Event.PILIH_KURSI,   State.KONFIRMASI,        "Valid"),
    ("stt14", State.KONFIRMASI,        Event.BATAL,         State.IDLE,              "Valid"),
    ("stt15", State.PEMBAYARAN_GAGAL,  Event.BATAL,         State.IDLE,              "Valid"),

    # ── Event Invalid (tidak sesuai state) ────────────────────────────────────────────
    ("stt16", State.IDLE,              Event.BAYAR_SUKSES,  State.IDLE,              "INVALID"),
    ("stt17", State.IDLE,              Event.CETAK_TIKET,   State.IDLE,              "INVALID"),
    ("stt18", State.PILIH_KURSI,       Event.CETAK_TIKET,   State.PILIH_KURSI,       "INVALID"),
    ("stt19", State.TIKET_TERBIT,      Event.BAYAR_SUKSES,  State.TIKET_TERBIT,      "INVALID"),
    ("stt20", State.PEMBAYARAN_GAGAL,  Event.CETAK_TIKET,   State.PEMBAYARAN_GAGAL,  "INVALID"),
]

class HasilUji:
    PASS = "PASS"
    FAIL = "FAIL"


def jalankan_uji_stt(test_id, state_awal, event, state_harapan, validitas):
    mesin.reset(state_awal)
    state_aktual, output = mesin.kirim_event(event)

    status = HasilUji.PASS if state_aktual == state_harapan else HasilUji.FAIL

    return {
        "id"            : test_id,
        "state_awal"    : state_awal,
        "event"         : event,
        "state_harapan" : state_harapan,
        "state_aktual"  : state_aktual,
        "status"        : status,
        "validitas"     : validitas,
        "output"        : output,
    }


def cetak_header():
    lebar = 115
    print("=" * lebar)
    print("  LAPORAN PENGUJIAN — STATE TRANSITION TESTING (STT)")
    print("  Simulasi Alur Pemesanan Tiket Bioskop")
    print("  UKPL IF-E | Millatina Hasya Sanendita | 123230191")
    print("=" * lebar)


def cetak_tabel(hasil_semua):
    col = {
        "id"      : 6,
        "s_awal"  : 22,
        "event"   : 20,
        "harapan" : 22,
        "aktual"  : 22,
        "status"  : 6,
        "valid"   : 9,
    }

    header = (
        f"{'ID':<{col['id']}} │ "
        f"{'State Awal':<{col['s_awal']}} │ "
        f"{'Event':<{col['event']}} │ "
        f"{'State Harapan':<{col['harapan']}} │ "
        f"{'State Aktual':<{col['aktual']}} │ "
        f"{'Status':<{col['status']}} │ "
        f"{'Validitas':<{col['valid']}}"
    )
    garis = "─" * len(header)

    print(f"\n{garis}")
    print(header)
    print(garis)

    kelompok_sebelum = None
    for h in hasil_semua:
        # Kelompok visual berdasarkan validitas
        kelompok = "── Alur Valid ──" if h["validitas"] == "Valid" else "── Event Invalid ──"
        if kelompok != kelompok_sebelum:
            if kelompok_sebelum is not None:
                print()
            kelompok_sebelum = kelompok

        status_tag = f"[{h['status']}]"
        baris = (
            f"{h['id']:<{col['id']}} │ "
            f"{h['state_awal']:<{col['s_awal']}} │ "
            f"{h['event']:<{col['event']}} │ "
            f"{h['state_harapan']:<{col['harapan']}} │ "
            f"{h['state_aktual']:<{col['aktual']}} │ "
            f"{status_tag:<{col['status']}} │ "
            f"{h['validitas']:<{col['valid']}}"
        )
        print(baris)

    print(garis)


def cetak_detail_output(hasil_semua):
    print(f"\n{'─'*70}")
    print("  DETAIL OUTPUT PER KASUS UJI")
    print(f"{'─'*70}")
    for h in hasil_semua:
        print(f"  [{h['id']:5}] {h['event']:<20} → {h['output']}")
    print(f"{'─'*70}")


def cetak_rekap(hasil_semua):
    total = len(hasil_semua)
    lulus = sum(1 for h in hasil_semua if h["status"] == HasilUji.PASS)
    gagal = total - lulus
    pct   = (lulus / total * 100) if total else 0

    valid_lulus   = sum(1 for h in hasil_semua if h["validitas"] == "Valid"   and h["status"] == HasilUji.PASS)
    invalid_lulus = sum(1 for h in hasil_semua if h["validitas"] == "INVALID" and h["status"] == HasilUji.PASS)

    print(f"\n{'─'*50}")
    print(f"  REKAP HASIL")
    print(f"{'─'*50}")
    print(f"  Total kasus uji       : {total}")
    print(f"  PASS                  : {lulus}")
    print(f"  FAIL                  : {gagal}")
    print(f"  Tingkat sukses        : {pct:.1f}%")
    print(f"{'─'*50}")
    print(f"  Alur valid PASS       : {valid_lulus} / {sum(1 for h in hasil_semua if h['validitas'] == 'Valid')}")
    print(f"  Event invalid PASS    : {invalid_lulus} / {sum(1 for h in hasil_semua if h['validitas'] == 'INVALID')}")
    print(f"{'─'*50}")

    if gagal > 0:
        print(f"\n  ⚠  Kasus uji yang GAGAL:")
        for h in hasil_semua:
            if h["status"] == HasilUji.FAIL:
                print(f"     • {h['id']} | Event: {h['event']} | Harapan: {h['state_harapan']} | Aktual: {h['state_aktual']}")
    else:
        print("\n  ✓  Semua kasus uji LULUS.")
    print()


def main():
    cetak_header()

    hasil_semua = []
    for kasus in KASUS_UJI_STT:
        hasil = jalankan_uji_stt(*kasus)
        hasil_semua.append(hasil)

    cetak_tabel(hasil_semua)
    cetak_detail_output(hasil_semua)
    cetak_rekap(hasil_semua)


if __name__ == "__main__":
    main()
