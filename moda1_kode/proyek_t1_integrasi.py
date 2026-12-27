import math

try:
    import matplotlib.pyplot as plt
    HAS_PLT = True
except ImportError:
    HAS_PLT = False


def f_bandwidth(t: float) -> float:
    """Model laju konsumsi bandwidth (Mbps) pada jam ke-t."""
    return 0.5 * (t ** 2) + 2.0 * t + 10.0


def integral_eksak(a: float, b: float) -> float:
    """Antiturunan eksak F(b) - F(a) untuk f(t) = 0.5t^2 + 2t + 10."""
    def F(x: float) -> float:
        return (0.5 / 3.0) * (x ** 3) + (x ** 2) + 10.0 * x
    return F(b) - F(a)


def validasi_interval(a: float, b: float, n: int, butuhkan_genap: bool = False):
    """Validasi batas interval dan jumlah sub-interval n."""
    if math.isnan(a) or math.isnan(b) or math.isinf(a) or math.isinf(b):
        return False, "Batas interval tidak valid (NaN/Inf)."
    if a > b:
        return False, f"Batas bawah (a={a}) lebih besar dari batas atas (b={b})."
    if n <= 0:
        return False, f"Jumlah sub-interval n={n} harus lebih besar dari 0."
    if butuhkan_genap and (n % 2 != 0):
        return False, f"Aturan Simpson 1/3 membutuhkan n genap, diterima n={n}."
    return True, ""


def metode_trapesium(func, a: float, b: float, n: int):
    """Hitung integral numerik dengan aturan trapesium komposit."""
    valid, pesan = validasi_interval(a, b, n, butuhkan_genap=False)
    if not valid:
        return None, pesan

    h = (b - a) / n
    total = 0.5 * (func(a) + func(b))
    for i in range(1, n):
        total += func(a + i * h)
    return total * h, "OK"


def metode_simpson(func, a: float, b: float, n: int):
    """Hitung integral numerik dengan aturan Simpson 1/3 komposit."""
    valid, pesan = validasi_interval(a, b, n, butuhkan_genap=True)
    if not valid:
        return None, pesan

    h = (b - a) / n
    total = func(a) + func(b)
    for i in range(1, n):
        koef = 4.0 if (i % 2 == 1) else 2.0
        total += koef * func(a + i * h)
    return (h / 3.0) * total, "OK"


def jalankan_eksperimen_utama():
    a, b = 0.0, 8.0
    eksak = integral_eksak(a, b)
    variasi_n = [4, 8, 16]

    print(f"Interval: [{a}, {b}] | Nilai Eksak: {eksak:.6f}")
    print("-" * 88)
    print(f"{'n':>3} | {'Trapesium':>12} | {'Galat Trap':>11} | {'Simpson':>12} | {'Galat Simp':>11} | {'Status'}")
    print("-" * 88)

    n_valid_plot = []
    err_trap_plot = []
    err_simp_plot = []

    for n in variasi_n:
        trap, st_trap = metode_trapesium(f_bandwidth, a, b, n)
        simp, st_simp = metode_simpson(f_bandwidth, a, b, n)

        err_trap = abs(eksak - trap) if trap is not None else float("nan")
        err_simp = abs(eksak - simp) if simp is not None else float("nan")

        trap_str = f"{trap:.6f}" if trap is not None else "N/A"
        simp_str = f"{simp:.6f}" if simp is not None else "N/A"
        et_str = f"{err_trap:.6e}" if trap is not None else "N/A"
        es_str = f"{err_simp:.6e}" if simp is not None else "N/A"

        print(f"{n:>3} | {trap_str:>12} | {et_str:>11} | {simp_str:>12} | {es_str:>11} | {st_trap}/{st_simp}")

        if trap is not None and simp is not None:
            n_valid_plot.append(n)
            err_trap_plot.append(max(err_trap, 1e-15))
            err_simp_plot.append(max(err_simp, 1e-15))

    print("\n--- Uji Kasus Batas ---")
    kasus_batas = [
        ("n = 0 (Trapesium)", metode_trapesium(f_bandwidth, 0.0, 8.0, 0)),
        ("n = 5 ganjil (Simpson)", metode_simpson(f_bandwidth, 0.0, 8.0, 5)),
        ("a > b (Trapesium)", metode_trapesium(f_bandwidth, 8.0, 0.0, 4)),
    ]
    for label, (hasil, pesan) in kasus_batas:
        print(f"[{label}] hasil={hasil} | pesan={pesan}")

    if HAS_PLT and n_valid_plot:
        plt.figure(figsize=(7, 4))
        plt.plot(n_valid_plot, err_trap_plot, marker="o", label="Galat Trapesium")
        plt.plot(n_valid_plot, err_simp_plot, marker="s", label="Galat Simpson")
        plt.yscale("log")
        plt.xlabel("Jumlah sub-interval (n)")
        plt.ylabel("Galat absolut (skala log)")
        plt.title("Perbandingan Galat T1: Trapesium vs Simpson")
        plt.legend()
        plt.grid(True, which="both", linestyle="--", linewidth=0.5)
        plt.tight_layout()
        plt.savefig("grafik_t1_galat.png", dpi=150)
        print("\nGrafik tersimpan sebagai 'grafik_t1_galat.png'.")


if __name__ == "__main__":
    jalankan_eksperimen_utama()
