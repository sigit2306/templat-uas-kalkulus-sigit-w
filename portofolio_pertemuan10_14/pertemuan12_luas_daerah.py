import os
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("gambar_visualisasi", exist_ok=True)


def jalankan_luas_daerah():
    x = sp.Symbol("x")
    f_atas = 4 * x - x ** 2
    f_bawah = x ** 2

    # Titik potong kedua kurva
    titik_potong = sorted(sp.solve(sp.Eq(f_atas, f_bawah), x))
    a, b = float(titik_potong[0]), float(titik_potong[1])
    luas = sp.integrate(f_atas - f_bawah, (x, a, b))

    print(f"Kurva atas  : y = {f_atas}")
    print(f"Kurva bawah : y = {f_bawah}")
    print(f"Titik potong: x = {a} dan x = {b}")
    print(f"Luas daerah : {luas} ({float(luas):.4f})")

    xs = np.linspace(a - 0.5, b + 0.5, 250)
    y_atas = 4 * xs - xs ** 2
    y_bawah = xs ** 2

    plt.figure(figsize=(7, 4))
    plt.plot(xs, y_atas, "g-", label="y = 4x - x² (atas)")
    plt.plot(xs, y_bawah, "r-", label="y = x² (bawah)")
    mask = (xs >= a) & (xs <= b)
    plt.fill_between(xs[mask], y_bawah[mask], y_atas[mask], color="teal", alpha=0.3, label=f"Luas = {float(luas):.3f}")
    plt.title("Pertemuan 12: Luas Daerah di Antara Dua Kurva")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.tight_layout()
    plt.savefig("gambar_visualisasi/p12_luas_daerah.png", dpi=150)
    print("Grafik tersimpan di gambar_visualisasi/p12_luas_daerah.png")


if __name__ == "__main__":
    jalankan_luas_daerah()
