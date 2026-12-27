"""CONTOH KERJA (Topik T1): Integrasi Numerik Trapesium & Simpson.

Catatan:
- Anda boleh menjadikan file ini sebagai contoh pola pengerjaan, lalu
  mengganti fungsi, batas, dan studi kasusnya dengan rancangan Anda sendiri.
- Tidak memerlukan widget/slider interaktif; cukup ubah nilai parameter
  di bagian KONFIGURASI INPUT untuk mengamati perubahan hasil.
"""
import math


# ==============================================================================
# 1. ABSTRAKSI & KONFIGURASI INPUT (Ubah bagian ini sesuai studi kasus Anda)
# ==============================================================================
def fungsi_laju(t):
    """Contoh model laju data (Mbps) terhadap waktu t (jam): f(t) = sin(t)."""
    return math.sin(t)


BATAS_BAWAH = 0.0       # a
BATAS_ATAS = math.pi    # b
DAFTAR_N = [4, 8, 16]   # Minimal 3 variasi jumlah sub-interval n


# ==============================================================================
# 2. DEKOMPOSISI & ALGORITMA PENYELESAIAN
# ==============================================================================
def validasi_input(a, b, n, wajib_genap=False):
    """Menangani kasus batas (edge cases) sebelum perhitungan dijalankan."""
    if n < 1:
        raise ValueError("Kasus batas: n harus bilangan bulat >= 1.")
    if wajib_genap and (n % 2 != 0 or n < 2):
        raise ValueError("Kasus batas: metode Simpson mewajibkan n genap >= 2.")
    if a >= b:
        raise ValueError("Kasus batas: batas bawah (a) harus lebih kecil dari (b).")


def hitung_trapesium(fungsi, a, b, n):
    """Menghitung hampiran integral dengan aturan Trapesium."""
    validasi_input(a, b, n, wajib_genap=False)
    h = (b - a) / n
    total = 0.5 * (fungsi(a) + fungsi(b))
    for i in range(1, n):
        total += fungsi(a + i * h)
    return h * total


def hitung_simpson(fungsi, a, b, n):
    """Menghitung hampiran integral dengan aturan Simpson 1/3."""
    validasi_input(a, b, n, wajib_genap=True)
    h = (b - a) / n
    total = fungsi(a) + fungsi(b)
    for i in range(1, n):
        pengali = 4 if i % 2 == 1 else 2
        total += pengali * fungsi(a + i * h)
    return (h / 3.0) * total


# ==============================================================================
# 3. EKSEKUSI UTAMA, PENGENALAN POLA & UJI KASUS BATAS
# ==============================================================================
def jalankan_analisis():
    nilai_eksak = 2.0  # Integral eksak sin(t) dari 0 sampai pi adalah 2.0

    print("=== HASIL PERBANDINGAN VARIASI PARAMETER n ===")
    print(f"{'n':<5} {'Trapesium':<14} {'Simpson':<14} {'Galat T':<12} {'Galat S':<12}")
    for n in DAFTAR_N:
        t_val = hitung_trapesium(fungsi_laju, BATAS_BAWAH, BATAS_ATAS, n)
        s_val = hitung_simpson(fungsi_laju, BATAS_BAWAH, BATAS_ATAS, n)
        galat_t = abs(t_val - nilai_eksak)
        galat_s = abs(s_val - nilai_eksak)
        print(f"{n:<5} {t_val:<14.8f} {s_val:<14.8f} {galat_t:<12.2e} {galat_s:<12.2e}")

    print("\n=== UJI KASUS BATAS (EDGE CASES) ===")
    # Kasus batas 1: n = 0
    try:
        hitung_trapesium(fungsi_laju, 0.0, math.pi, 0)
    except ValueError as err:
        print("[LULUS UJI 1 - n=0]:", err)

    # Kasus batas 2: n ganjil pada Simpson
    try:
        hitung_simpson(fungsi_laju, 0.0, math.pi, 5)
    except ValueError as err:
        print("[LULUS UJI 2 - n ganjil]:", err)


if __name__ == "__main__":
    jalankan_analisis()
