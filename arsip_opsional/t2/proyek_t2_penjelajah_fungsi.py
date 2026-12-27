import math

try:
    import matplotlib.pyplot as plt
    HAS_PLT = True
except ImportError:
    HAS_PLT = False


def f_mulus(x: float) -> float:
    """Waktu respons dasar (detik) untuk fungsi kuadrat mulus."""
    return 0.0002 * (x ** 2) + 0.01 * x + 0.5


def df_mulus_analitik(x: float) -> float:
    """Turunan analitis f_mulus."""
    return 0.0004 * x + 0.01


def g_diskontinu(x: float, kapasitas_maks: float = 100.0):
    """Waktu respons rasional dengan asimtot vertikal di x == kapasitas_maks."""
    if math.isnan(x) or math.isinf(x):
        return None, "ERROR: Input NaN/Inf."
    penyebut = kapasitas_maks - x
    if abs(penyebut) < 1e-12:
        return None, f"ERROR: Pembagian dengan nol di x={x} (kapasitas penuh)."
    return (20.0 / penyebut) + 1.0, "OK"


def dg_diskontinu_analitik(x: float, kapasitas_maks: float = 100.0):
    """Turunan analitis g_diskontinu untuk x != kapasitas_maks."""
    penyebut = kapasitas_maks - x
    if abs(penyebut) < 1e-12:
        return None
    return 20.0 / (penyebut ** 2)


def turunan_numerik(func, x: float, h: float = 1e-5) -> float:
    """Aproksimasi turunan pertama menggunakan beda tengah."""
    return (func(x + h) - func(x - h)) / (2.0 * h)


def analisis_limit_kiri_kanan(titik_kritis: float = 100.0):
    """Evaluasi perilaku g_diskontinu mendekati titik kritis dari kiri dan kanan."""
    deltas = [10.0, 1.0, 0.1, 0.01, 0.001]
    print(f"\n=== Analisis Limit di x -> {titik_kritis} (g_diskontinu) ===")
    print(f"{'delta':>8} | {'x_kiri':>10} | {'g(x_kiri)':>14} | {'x_kanan':>10} | {'g(x_kanan)':>14}")
    print("-" * 70)
    for d in deltas:
        xk = titik_kritis - d
        xp = titik_kritis + d
        yk, _ = g_diskontinu(xk, titik_kritis)
        yp, _ = g_diskontinu(xp, titik_kritis)
        print(f"{d:>8.3f} | {xk:>10.3f} | {yk:>14.4f} | {xp:>10.3f} | {yp:>14.4f}")


def jalankan_eksperimen_t2():
    kapasitas = 100.0
    titik_uji = [0.0, 50.0, 80.0, 95.0, 100.0, 105.0, 120.0]

    print(f"Kapasitas Maksimal: {kapasitas}")
    print(f"{'x':>6} | {'f_mulus':>8} | {'f\'_num':>8} | {'g_disk':>12} | {'g\'_ana':>12} | {'Status g'}")
    print("-" * 78)

    xs_plot, g_plot, f_plot = [], [], []
    for x in titik_uji:
        fm = f_mulus(x)
        f_prime_num = turunan_numerik(f_mulus, x)
        gd, st = g_diskontinu(x, kapasitas)
        gp_ana = dg_diskontinu_analitik(x, kapasitas)

        gd_str = f"{gd:>12.4f}" if gd is not None else f"{'N/A':>12}"
        gp_str = f"{gp_ana:>12.4f}" if gp_ana is not None else f"{'N/A':>12}"
        print(f"{x:>6.1f} | {fm:>8.4f} | {f_prime_num:>8.4f} | {gd_str} | {gp_str} | {st}")

        if gd is not None and abs(x - kapasitas) > 1.0:
            xs_plot.append(x)
            g_plot.append(gd)
            f_plot.append(fm)

    analisis_limit_kiri_kanan(kapasitas)

    print("\n--- Uji Kasus Batas ---")
    for label, val in [
        ("Tepat di kapasitas (x=100)", g_diskontinu(100.0, kapasitas)),
        ("Input NaN", g_diskontinu(float("nan"), kapasitas)),
        ("Beban negatif (x=-10)", g_diskontinu(-10.0, kapasitas)),
    ]:
        print(f"[{label}] -> {val}")

    if HAS_PLT and xs_plot:
        # Urutkan berdasarkan x agar garis plot rapi
        data_sorted = sorted(zip(xs_plot, f_plot, g_plot), key=lambda t: t[0])
        xs_s = [t[0] for t in data_sorted]
        fs_s = [t[1] for t in data_sorted]
        gs_s = [t[2] for t in data_sorted]

        plt.figure(figsize=(7, 4))
        plt.plot(xs_s, fs_s, marker="o", label="f_mulus (kontinu)")
        plt.plot(xs_s, gs_s, marker="x", label="g_diskontinu (di luar [99,101])")
        plt.axvline(kapasitas, color="red", linestyle="--", label="Asimtot x=100")
        plt.xlabel("Beban sistem (x)")
        plt.ylabel("Waktu respons (detik)")
        plt.title("T2: Perbandingan Fungsi Mulus vs Diskontinu")
        plt.legend()
        plt.grid(True, linestyle="--", linewidth=0.5)
        plt.tight_layout()
        plt.savefig("grafik_t2_fungsi.png", dpi=150)
        print("\nGrafik tersimpan sebagai 'grafik_t2_fungsi.png'.")


if __name__ == "__main__":
    jalankan_eksperimen_t2()
