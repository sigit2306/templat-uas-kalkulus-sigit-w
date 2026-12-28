import os
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("gambar_visualisasi", exist_ok=True)


def jalankan_substitusi():
    x = sp.Symbol("x")
    # Contoh: integral 2x * (x^2 + 1)^3 dx  -> u = x^2 + 1, du = 2x dx
    f_expr = 2 * x * (x ** 2 + 1) ** 3
    anti_turunan = sp.integrate(f_expr, x)
    a, b = 0, 2
    integral_tentu = sp.integrate(f_expr, (x, a, b))

    print("Fungsi f(x)       :", f_expr)
    print("Anti-turunan F(x) :", sp.simplify(anti_turunan), "+ C")
    print(f"Integral [{a}, {b}]  :", integral_tentu, f"({float(integral_tentu):.4f})")

    f_num = sp.lambdify(x, f_expr, "numpy")
    xs = np.linspace(a, b, 200)
    ys = f_num(xs)

    plt.figure(figsize=(7, 4))
    plt.plot(xs, ys, "purple", label="f(x) = 2x(x² + 1)³")
    plt.fill_between(xs, ys, alpha=0.25, color="purple", label=f"Luas = {float(integral_tentu):.1f}")
    plt.title("Pertemuan 11: Integral Substitusi pada [0, 2]")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.tight_layout()
    plt.savefig("gambar_visualisasi/p11_substitusi.png", dpi=150)
    print("Grafik tersimpan di gambar_visualisasi/p11_substitusi.png")


if __name__ == "__main__":
    jalankan_substitusi()
