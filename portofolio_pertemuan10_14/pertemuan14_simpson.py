import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("gambar_visualisasi", exist_ok=True)


def f(x):
    return x ** 2 + 1.0


def simpson_1_3(func, a, b, n):
    if n <= 0 or n % 2 != 0:
        raise ValueError("Metode Simpson 1/3 membutuhkan n genap dan > 0.")
    h = (b - a) / n
    xs = np.linspace(a, b, n + 1)
    ys = func(xs)
    total = ys[0] + ys[-1] + 4.0 * np.sum(ys[1:-1:2]) + 2.0 * np.sum(ys[2:-2:2])
    return (h / 3.0) * total, xs, ys


if __name__ == "__main__":
    a, b, n = 0.0, 4.0, 4
    eksak = (4.0 ** 3) / 3.0 + 4.0
    approx, xs, ys = simpson_1_3(f, a, b, n)

    print(f"Metode Simpson 1/3 (n={n}) pada [{a}, {b}]")
    print(f"Hasil Simpson : {approx:.6f}")
    print(f"Nilai Eksak   : {eksak:.6f}")
    print(f"Galat Absolut : {abs(eksak - approx):.6e}")

    x_kurva = np.linspace(a, b, 200)
    plt.figure(figsize=(7, 4))
    plt.plot(x_kurva, f(x_kurva), "g-", label="f(x) = x² + 1")
    plt.scatter(xs, ys, color="red", zorder=5, label=f"Titik Simpson (n={n})")
    plt.fill_between(x_kurva, f(x_kurva), alpha=0.2, color="green")
    plt.title("Pertemuan 14: Metode Simpson 1/3")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.tight_layout()
    plt.savefig("gambar_visualisasi/simpson_parabola.png", dpi=150)
    print("Grafik tersimpan di gambar_visualisasi/simpson_parabola.png")
