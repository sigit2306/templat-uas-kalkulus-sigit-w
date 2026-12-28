import math

try:
    import matplotlib.pyplot as plt
    HAS_PLT = True
except ImportError:
    HAS_PLT = False


def validasi_parameter_batas(target: float, toleransi_aman: float, toleransi_kritis: float):
    """Pastikan parameter ambang batas konsisten secara matematis."""
    if any(math.isnan(v) or math.isinf(v) for v in (target, toleransi_aman, toleransi_kritis)):
        return False, "Parameter batas tidak valid (NaN/Inf)."
    if toleransi_aman <= 0 or toleransi_kritis <= 0:
        return False, "Toleransi harus lebih besar dari 0."
    if toleransi_aman >= toleransi_kritis:
        return False, "Toleransi aman harus lebih kecil dari toleransi kritis."
    return True, "OK"


def evaluasi_suhu_server(
    suhu: float,
    target: float = 55.0,
    toleransi_aman: float = 15.0,
    toleransi_kritis: float = 25.0,
    batas_fisik_min: float = -273.15,
):
    """Evaluasi pertidaksamaan nilai mutlak, status, dan skor risiko termal."""
    ok_param, pesan_param = validasi_parameter_batas(target, toleransi_aman, toleransi_kritis)
    if not ok_param:
        return {"valid": False, "status": "ERROR_PARAMETER", "skor": None, "pesan": pesan_param}

    if math.isnan(suhu) or math.isinf(suhu):
        return {"valid": False, "status": "INPUT_TIDAK_VALID", "skor": None, "pesan": "Suhu NaN/Inf."}

    if suhu < batas_fisik_min:
        return {
            "valid": False,
            "status": "INPUT_TIDAK_VALID",
            "skor": None,
            "pesan": f"Suhu {suhu} C di bawah nol absolut.",
        }

    deviasi = abs(suhu - target)
    if deviasi <= toleransi_aman:
        skor = (deviasi / toleransi_aman) * 50.0
        status = "AMAN"
    elif deviasi <= toleransi_kritis:
        skor = 50.0 + ((deviasi - toleransi_aman) / (toleransi_kritis - toleransi_aman)) * 50.0
        status = "PERINGATAN"
    else:
        skor = 100.0
        status = "KRITIS"

    return {
        "valid": True,
        "status": status,
        "deviasi": deviasi,
        "skor": round(skor, 2),
        "pesan": "OK",
    }


def jalankan_eksperimen_t4():
    target = 55.0
    variasi_toleransi = [
        (10.0, 20.0),
        (15.0, 25.0),
        (20.0, 30.0),
    ]

    print("=== Variasi Parameter Domain Aman & Kritis ===")
    for t_aman, t_kritis in variasi_toleransi:
        dom_aman = (target - t_aman, target + t_aman)
        dom_kritis = (target - t_kritis, target + t_kritis)
        print(f"Aman={dom_aman} | Kritis={dom_kritis}")

    sampel_suhu = [25.0, 40.0, 55.0, 70.0, 78.0, 80.0, 92.0]
    print("\n=== Evaluasi Sampel (delta_aman=15, delta_kritis=25) ===")
    print(f"{'Suhu':>7} | {'Deviasi':>8} | {'Status':>10} | {'Skor':>6}")
    print("-" * 48)
    for s in sampel_suhu:
        res = evaluasi_suhu_server(s)
        print(f"{s:>7.1f} | {res['deviasi']:>8.1f} | {res['status']:>10} | {res['skor']:>6.2f}")

    print("\n--- Uji Kasus Batas ---")
    kasus_batas = [
        ("Tepi bawah aman (40.0)", evaluasi_suhu_server(40.0)),
        ("Tepi atas kritis (80.0)", evaluasi_suhu_server(80.0)),
        ("Di bawah nol absolut (-300.0)", evaluasi_suhu_server(-300.0)),
        ("Input NaN", evaluasi_suhu_server(float("nan"))),
        ("Parameter terbalik (aman=25, kritis=15)", evaluasi_suhu_server(55.0, toleransi_aman=25.0, toleransi_kritis=15.0)),
    ]
    for label, hasil in kasus_batas:
        print(f"[{label}] -> {hasil}")

    if HAS_PLT:
        xs = [20.0 + i * 1.0 for i in range(76)]
        ys = [evaluasi_suhu_server(x)["skor"] for x in xs]

        plt.figure(figsize=(7, 4))
        plt.plot(xs, ys, label="Skor risiko termal")
        plt.axvspan(40.0, 70.0, color="green", alpha=0.12, label="Domain aman [40, 70]")
        plt.axvspan(30.0, 40.0, color="orange", alpha=0.12, label="Zona peringatan")
        plt.axvspan(70.0, 80.0, color="orange", alpha=0.12)
        plt.xlabel("Suhu server (C)")
        plt.ylabel("Skor risiko (0-100)")
        plt.title("T4: Pemetaan Domain & Range Risiko Termal")
        plt.legend(loc="best")
        plt.grid(True, linestyle="--", linewidth=0.5)
        plt.tight_layout()
        plt.savefig("grafik_t4_domain_range.png", dpi=150)
        print("\nGrafik tersimpan sebagai 'grafik_t4_domain_range.png'.")


if __name__ == "__main__":
    jalankan_eksperimen_t4()
