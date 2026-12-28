# ARSIP MODA 2: RINGKASAN ALGORITMA & TRACE TABLE (T2–T4)

Dokumen ini merupakan arsip opsional pendamping implementasi Python di folder `arsip_opsional/`. Seluruh penelusuran manual disusun untuk memastikan setiap topik cadangan tetap dapat dipertanggungjawabkan secara logis.

---

## 1. T2 — Penjelajah Fungsi (Limit, Kontinuitas & Turunan)

* **Model Diskontinu:** $g(x) = \frac{20}{100 - x} + 1$, titik kritis (asimtot vertikal) di $x = 100$.
* **Pseudocode Validasi:**
  ```text
  JIKA (x adalah NaN/Inf) ATAU (|100 - x| < 1e-12) MAKA
      KEMBALIKAN (NULL, "ERROR: Pembagian dengan nol atau input tidak valid")
  SELESAI JIKA
  KEMBALIKAN (20 / (100 - x)) + 1
  ```

### Tabel Penelusuran Limit Kiri & Kanan ($x \to 100$)

| $\delta$ | $x_{\text{kiri}} = 100 - \delta$ | $g(x_{\text{kiri}})$ | $x_{\text{kanan}} = 100 + \delta$ | $g(x_{\text{kanan}})$ |
|---:|---:|---:|---:|---:|
| $10.0$ | $90.0$ | $3.0000$ | $110.0$ | $-1.0000$ |
| $1.0$ | $99.0$ | $21.0000$ | $101.0$ | $-19.0000$ |
| $0.1$ | $99.9$ | $201.0000$ | $100.1$ | $-199.0000$ |
| $0.0$ | $100.0$ | `ERROR` (div/0) | $100.0$ | `ERROR` (div/0) |

---

## 2. T3 — Optimasi Sederhana (Titik Kritis & Nilai Ekstrim)

* **Model Biaya:** $C(x) = 2x^2 - 24x + 150 + \frac{200}{x}$, turunan $C'(x) = 4x - 24 - \frac{200}{x^2}$ pada domain $[1, 20]$.
* **Pseudocode Bisection (Ringkas):**
  ```text
  JIKA (a > b) ATAU (a <= 0) MAKA KEMBALIKAN ERROR
  JIKA C'(a) * C'(b) > 0 MAKA KEMBALIKAN "Tidak ada perubahan tanda"
  ULANGI:
      mid = (a + b) / 2
      JIKA C'(a) * C'(mid) < 0 MAKA b = mid LAINNYA a = mid
  ```

### Tabel Penelusuran 3 Iterasi Awal Bisection ($k = 200$, $[a, b] = [1, 20]$)

| Iterasi | $a$ | $b$ | $\text{mid}$ | $C'(\text{mid})$ | Tanda $C'(a) \cdot C'(\text{mid})$ | Aksi Interval Baru |
|---:|---:|---:|---:|---:|:---:|:---|
| 1 | 1.000 | 20.000 | 10.500 | $+16.186$ | Negatif ($- \cdot +$) | $b \leftarrow 10.500$ |
| 2 | 1.000 | 10.500 | 5.750 | $-7.049$ | Positif ($- \cdot -$) | $a \leftarrow 5.750$ |
| 3 | 5.750 | 10.500 | 8.125 | $+5.470$ | Negatif ($- \cdot +$) | $b \leftarrow 8.125$ |

*(Titik optimum kontinu berada di kisaran $x_{\text{opt}} \approx 7.12$.)*

---

## 3. T4 — Pemetaan Batas Data (Domain, Range & Pertidaksamaan)

* **Aturan Nilai Mutlak:** Target suhu $55.0^\circ\text{C}$, toleransi aman $\delta_{\text{aman}} = 15.0^\circ\text{C}$, toleransi kritis $\delta_{\text{kritis}} = 25.0^\circ\text{C}$.
  * `AMAN`: $|T - 55| \le 15 \implies [40, 70]^\circ\text{C}$
  * `PERINGATAN`: $15 < |T - 55| \le 25$
  * `KRITIS`: $|T - 55| > 25$

### Tabel Penelusuran Evaluasi Suhu

| Input Suhu $T$ ($^\circ\text{C}$) | Valid Fisik ($\ge -273.15$)? | Deviasi $\vert T - 55 \vert$ | Kondisi Terpenuhi | Status | Skor Risiko |
|---:|:---:|---:|:---|:---:|---:|
| $-300.0$ | Tidak | — | `< -273.15` | `INPUT_TIDAK_VALID` | `NULL` |
| $40.0$ | Ya | $15.0$ | $\le 15$ | `AMAN` | $50.00$ |
| $55.0$ | Ya | $0.0$ | $\le 15$ | `AMAN` | $0.00$ |
| $78.0$ | Ya | $23.0$ | $15 < d \le 25$ | `PERINGATAN` | $90.00$ |
| $92.0$ | Ya | $37.0$ | $> 25$ | `KRITIS` | $100.00$ |
