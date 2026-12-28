import os
import matplotlib.pyplot as plt
import numpy as np

os.makedirs("gambar_visualisasi", exist_ok=True)


def f(x):
    return 0.5 * (x ** 2) + 1.0


def riemann_sum(func, a, b, n, metode="kiri"):
    h = (b - a) / n
    if metode == "kiri":
        xs = np.linspace(a, b - h, n)
    elif metode == "kanan":
        xs = np.linspace(a + h, b, n)
    elif metode == "tengah":
        xs = np.linspace(a + h / 2, b - h / 2, n)
    else:
        raise ValueError("Metode harus 'kiri', 'kanan', atau 'tengah'.")
    return float(np.sum(func(xs) * h)), xs, h


if __name__ == "__main__":
    a, b, n = 0.0, 4.0, 8
    eksak = (0.5 / 3.0) * (b ** 3 - a ** 3) + (b - a)

    print(f"Fungsi: f(x) = 0.5x^2 + 1 pada [{a}, {b}] dengan n={n}")
    print(f"Nilai Eksak: {eksak:.6f}")
    for m in ("kiri", "kanan", "tengah"):
        val, _, _ = riemann_sum(f, a, b, n, metode=m)
        print(f"Riemann {m.capitalize():>6}: {val:.6f} | Galat: {abs(eksak - val):.6f}")

    # Visualisasi Riemann Kiri
    _, xs_kiri, h = riemann_sum(f, a, b, n, metode="kiri")
    x_kurva = np.linspace(a, b, 200)
    plt.figure(figsize=(7, 4))
    plt.plot(x_kurva, f(x_kurva), "b-", label="f(x) = 0.5x² + 1")
    plt.bar(xs_kiri, f(xs_kiri), width=h, align="edge", alpha=0.3, edgecolor="black", label=f"Riemann Kiri (n={n})")
    plt.title("Pertemuan 10: Aproksimasi Jumlah Riemann Kiri")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.tight_layout()
    plt.savefig("gambar_visualisasi/p10_riemann_kiri.png", dpi=150)
    print("Grafik tersimpan di gambar_visualisasi/p10_riemann_kiri.png")
