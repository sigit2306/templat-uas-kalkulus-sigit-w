import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("gambar_visualisasi", exist_ok=True)


def jalankan_visualisasi():
    t = np.linspace(0, 10, 200)
    beban = 5 * np.sin(t) + 0.5 * t ** 2 + 10
    laju = 5 * np.cos(t) + t  # Turunan analitis d(beban)/dt

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 6), sharex=True)

    ax1.plot(t, beban, "b-", label="Beban server B(t)")
    ax1.set_title("Visualisasi Fungsi Beban Server dan Laju Perubahannya")
    ax1.set_ylabel("Beban (Mbps)")
    ax1.legend()
    ax1.grid(True, linestyle="--", linewidth=0.5)

    ax2.plot(t, laju, "r-", label="Laju perubahan B'(t)")
    ax2.set_xlabel("Waktu t (jam)")
    ax2.set_ylabel("Laju (Mbps/jam)")
    ax2.legend()
    ax2.grid(True, linestyle="--", linewidth=0.5)

    plt.tight_layout()
    plt.savefig("gambar_visualisasi/grafik_laju_server.png", dpi=150)
    print("Grafik tersimpan di gambar_visualisasi/grafik_laju_server.png")


if __name__ == "__main__":
    jalankan_visualisasi()
