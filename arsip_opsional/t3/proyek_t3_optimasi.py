import math

try:
    import matplotlib.pyplot as plt
    HAS_PLT = True
except ImportError:
    HAS_PLT = False


def biaya_operasional(x: float, k_penalti: float = 200.0) -> float:
    """Model biaya operasional C(x) untuk alokasi sumber daya x > 0."""
    return 2.0 * (x ** 2) - 24.0 * x + 150.0 + (k_penalti / x)


def turunan_pertama_analitik(x: float, k_penalti: float = 200.0) -> float:
    """C'(x) = 4x - 24 - k / x^2."""
    return 4.0 * x - 24.0 - (k_penalti / (x ** 2))


def turunan_kedua_analitik(x: float, k_penalti: float = 200.0) -> float:
    """C''(x) = 4 + 2k / x^3."""
    return 4.0 + (2.0 * k_penalti / (x ** 3))


def cari_titik_kritis_bisection(
    k_penalti: float = 200.0,
    low: float = 1.0,
    high: float = 20.0,
    tol: float = 1e-7,
    max_iter: int = 100,
):
    """Cari akar C'(x) = 0 pada [low, high] dengan metode bisection."""
    if math.isnan(low) or math.isnan(high) or low <= 0 or high <= 0:
        return None, "ERROR: Batas pencarian titik kritis harus > 0 dan valid."
    if low >= high:
        return None, f"ERROR: Batas bawah ({low}) harus lebih kecil dari batas atas ({high})."

    f_low = turunan_pertama_analitik(low, k_penalti)
    f_high = turunan_pertama_analitik(high, k_penalti)

    if abs(f_low) < tol:
        return low, "OK (di batas bawah)"
    if abs(f_high) < tol:
        return high, "OK (di batas atas)"
    if f_low * f_high > 0:
        return None, "Tidak ada perubahan tanda C'(x) pada rentang yang diuji."

    a, b = low, high
    for _ in range(max_iter):
        mid = 0.5 * (a + b)
        f_mid = turunan_pertama_analitik(mid, k_penalti)
        if abs(f_mid) < tol or (b - a) * 0.5 < tol:
            return mid, "OK"
        if f_low * f_mid < 0:
            b = mid
            f_high = f_mid
        else:
            a = mid
            f_low = f_mid

    return 0.5 * (a + b), "OK (batas iterasi)"


def evaluasi_domain_dan_optimum(a: float, b: float, k_penalti: float = 200.0):
    """Evaluasi nilai ekstrem pada batas domain dan titik kritis interior."""
    if a > b:
        return None, f"ERROR: Batas domain tidak valid (a={a} > b={b})."
    if a <= 0:
        return None, f"ERROR: Domain alokasi harus > 0 untuk model 1/x (a={a})."

    kandidat = [
        ("Batas bawah", a, biaya_operasional(a, k_penalti)),
        ("Batas atas", b, biaya_operasional(b, k_penalti)),
    ]

    x_krit, status_krit = cari_titik_kritis_bisection(k_penalti, low=a, high=b)
    if x_krit is not None:
        c_krit = biaya_operasional(x_krit, k_penalti)
        c2 = turunan_kedua_analitik(x_krit, k_penalti)
        jenis = "Minimum lokal" if c2 > 0 else ("Maksimum lokal" if c2 < 0 else "Titik belok")
        kandidat.append((f"Titik kritis ({jenis})", x_krit, c_krit))

    minimum = min(kandidat, key=lambda item: item[2])
    maksimum = max(kandidat, key=lambda item: item[2])
    return {
        "kandidat": kandidat,
        "minimum": minimum,
        "maksimum": maksimum,
        "status_krit": status_krit,
    }, "OK"


def jalankan_eksperimen_t3():
    a, b = 1.0, 20.0
    variasi_k = [100.0, 200.0, 400.0]

    print(f"Domain alokasi: [{a}, {b}]")
    print(f"{'k_penalti':>10} | {'x_opt':>10} | {'C_min':>12} | {'C_max_dom':>12} | {'Status'}")
    print("-" * 72)

    kurva_utama = []
    for k in variasi_k:
        res, st = evaluasi_domain_dan_optimum(a, b, k_penalti=k)
        x_min, c_min = res["minimum"][1], res["minimum"][2]
        c_max = res["maksimum"][2]
        print(f"{k:>10.1f} | {x_min:>10.4f} | {c_min:>12.4f} | {c_max:>12.4f} | {st} ({res['status_krit']})")

        if k == 200.0:
            steps = 80
            for i in range(steps + 1):
                x = a + (b - a) * i / steps
                kurva_utama.append((x, biaya_operasional(x, k)))

    print("\n--- Uji Kasus Batas ---")
    for label, hasil in [
        ("Domain terbalik (a=20, b=1)", evaluasi_domain_dan_optimum(20.0, 1.0, 200.0)),
        ("Batas menyentuh nol (a=0, b=20)", evaluasi_domain_dan_optimum(0.0, 20.0, 200.0)),
        ("Rentang sempit tanpa akar (a=1, b=2)", evaluasi_domain_dan_optimum(1.0, 2.0, 200.0)),
    ]:
        print(f"[{label}] -> {hasil}")

    if HAS_PLT and kurva_utama:
        xs = [p[0] for p in kurva_utama]
        ys = [p[1] for p in kurva_utama]
        res_main, _ = evaluasi_domain_dan_optimum(a, b, 200.0)
        x_opt, c_opt = res_main["minimum"][1], res_main["minimum"][2]

        plt.figure(figsize=(7, 4))
        plt.plot(xs, ys, label="C(x), k=200")
        plt.scatter([x_opt], [c_opt], color="red", zorder=5, label=f"Minimum x={x_opt:.2f}")
        plt.xlabel("Alokasi sumber daya (x)")
        plt.ylabel("Biaya operasional C(x)")
        plt.title("T3: Optimasi Biaya Operasional pada Domain [1, 20]")
        plt.legend()
        plt.grid(True, linestyle="--", linewidth=0.5)
        plt.tight_layout()
        plt.savefig("grafik_t3_optimasi.png", dpi=150)
        print("\nGrafik tersimpan sebagai 'grafik_t3_optimasi.png'.")


if __name__ == "__main__":
    jalankan_eksperimen_t3()
