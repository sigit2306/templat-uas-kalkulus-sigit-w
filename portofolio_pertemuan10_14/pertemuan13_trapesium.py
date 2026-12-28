import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("gambar_visualisasi", exist_ok=True)


def f(x):
    return np.sin(x) + 2.0


def trapesium(func, a, b, n):
    if n <= 0:
        raise ValueError("n harus lebih besar dari 0.")
    h = (b - a) / n
    xs = np.linspace(a, b, n + 1)
    ys = func(xs)
    hasil = h * (0.5 * ys[0] + np.sum(ys[1:-1]) + 0.5 * ys[-1])
    return hasil, xs, ys


if __name__ == "__main__":
    a, b, n = 0.0, np.pi, 4
    eksak = 2.0 + 2.0 * np.pi
    approx, xs, ys = trapesium(f, a, b, n)

    print(f"Metode Trapesium (n={n}) pada [0, pi]")
    print(f"Hasil Trapesium : {approx:.6f}")
    print(f"Nilai Eksak     : {eksak:.6f}")
    print(f"Galat Absolut   : {abs(eksak - approx):.6f}")

    x_kurva = np.linspace(a, b, 200)
    plt.figure(figsize=(7, 4))
    plt.plot(x_kurva, f(x_kurva), "b-", label="f(x) = sin(x) + 2")
    plt.plot(xs, ys, "ro--", label=f"Segmen Trapesium (n={n})")
    plt.fill_between(xs, ys, alpha=0.2, color="orange")
    plt.title("Pertemuan 13: Metode Trapesium")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.tight_layout()
    plt.savefig("gambar_visualisasi/trapesium_n4.png", dpi=150)
    print("Grafik tersimpan di gambar_visualisasi/trapesium_n4.png")
