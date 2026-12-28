# MODA 2: ALGORITMA & TABEL PENELUSURAN (TRACE TABLE)
**Topik T1 — Integrasi Numerik: Metode Trapesium & Simpson 1/3**

* **Mata Kuliah:** Kalkulus (TI0103) — Semester 1, Teknik Informatika, STMIK Antar Bangsa
* **Nama Mahasiswa:** `[Isi Nama Lengkap]`
* **NIM:** `[Isi NIM]`
* **Studi Kasus:** Akumulasi konsumsi *bandwidth* server pada selang waktu $t \in [0, 8]$ jam dengan model $f(t) = 0.5t^2 + 2t + 10$.
* **Nilai Eksak Analitis:**
  $$F(t) = \frac{0.5}{3}t^3 + t^2 + 10t \implies \int_{0}^{8} f(t)\,dt = F(8) - F(0) = \frac{256}{3} + 64 + 80 \approx 229.333333$$

---

## 1. Empat Pilar Computational Thinking (Versi Moda 2)

1. **Dekomposisi:** Memecah proses menjadi (a) validasi parameter ($a, b, n$), (b) penentuan lebar langkah $h$ dan titik simpul $t_i$, (c) evaluasi $f(t_i)$, (d) akumulasi berbobot Trapesium dan Simpson 1/3, serta (e) perhitungan galat terhadap nilai eksak.
2. **Abstraksi:** Mengabaikan lonjakan trafik sesaat dan memodelkan laju *bandwidth* sebagai fungsi kuadrat kontinu $f(t) = 0.5t^2 + 2t + 10$.
3. **Pengenalan Pola:** Bobot pada metode Trapesium mengikuti pola $(0.5, 1, 1, \dots, 1, 0.5)$, sedangkan bobot pada metode Simpson 1/3 mengikuti pola $(1, 4, 2, 4, \dots, 2, 4, 1)$. Saat $n$ digandakan, galat Trapesium turun sekitar 4 kali lipat.
4. **Algoritma:** Menggunakan *guard clause* sebelum perhitungan utama agar kasus batas ($n \le 0$, $n$ ganjil pada Simpson, atau $a > b$) langsung tertangkap dengan pesan yang jelas.

---

## 2. Pseudocode Baku

```text
MULAI
  INPUT a, b, n
  JIKA (a > b) ATAU (n <= 0) MAKA
      TAMPILKAN "ERROR: Input batas atau jumlah sub-interval tidak valid."
      BERHENTI
  SELESAI JIKA

  h = (b - a) / n

  // --- Bagian A: Metode Trapesium Komposit ---
  total_trap = 0.5 * (f(a) + f(b))
  UNTUK i = 1 SAMPAI n - 1:
      t_i = a + i * h
      total_trap = total_trap + f(t_i)
  AKHIR UNTUK
  hasil_trap = total_trap * h

  // --- Bagian B: Metode Simpson 1/3 Komposit ---
  JIKA (n MOD 2 != 0) MAKA
      hasil_simp = NULL
      pesan_simp = "ERROR: Aturan Simpson 1/3 membutuhkan n genap."
  LAINNYA
      total_simp = f(a) + f(b)
      UNTUK i = 1 SAMPAI n - 1:
          t_i = a + i * h
          JIKA (i MOD 2 == 1) MAKA
              koef = 4
          LAINNYA
              koef = 2
          SELESAI JIKA
          total_simp = total_simp + (koef * f(t_i))
      AKHIR UNTUK
      hasil_simp = (h / 3) * total_simp
      pesan_simp = "OK"
  SELESAI JIKA

  TAMPILKAN hasil_trap, hasil_simp, pesan_simp
SELESAI
```

---

## 3. Tabel Penelusuran Langkah (Trace Table) Manual

**Parameter Uji:** $a = 0$, $b = 8$, $n = 4$ (sehingga lebar langkah $h = \frac{8 - 0}{4} = 2.0$).

### 3.1 Evaluasi Titik Simpul & Akumulasi Berbobot

| Iterasi ($i$) | $t_i = a + i \cdot h$ | $f(t_i) = 0.5t_i^2 + 2t_i + 10$ | Bobot Trapesium | Kontribusi Trap | `total_trap` (Kumulatif) | Bobot Simpson | Kontribusi Simp | `total_simp` (Kumulatif) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 (Awal) | 0.0 | $0 + 0 + 10 = 10.0$ | 0.5 | $5.0$ | $5.0$ | 1 | $10.0$ | $10.0$ |
| 1 | 2.0 | $2 + 4 + 10 = 16.0$ | 1.0 | $16.0$ | $21.0$ | 4 | $64.0$ | $74.0$ |
| 2 | 4.0 | $8 + 8 + 10 = 26.0$ | 1.0 | $26.0$ | $47.0$ | 2 | $52.0$ | $126.0$ |
| 3 | 6.0 | $18 + 12 + 10 = 40.0$ | 1.0 | $40.0$ | $87.0$ | 4 | $160.0$ | $286.0$ |
| 4 (Akhir) | 8.0 | $32 + 16 + 10 = 58.0$ | 0.5 | $29.0$ | **$116.0$** | 1 | $58.0$ | **$344.0$** |

### 3.2 Perhitungan Akhir & Galat ($n = 4$)

* **Metode Trapesium:**
  $$\text{hasil\_trap} = \text{total\_trap} \times h = 116.0 \times 2.0 = 232.000000$$
  $$\text{galat\_trap} = \vert{}229.333333 - 232.000000\vert{} = 2.666667$$

* **Metode Simpson 1/3:**
  $$\text{hasil\_simp} = \text{total\_simp} \times \frac{h}{3} = 344.0 \times \frac{2.0}{3} = \frac{688.0}{3} \approx 229.333333$$
  $$\text{galat\_simp} = \vert{}229.333333 - 229.333333\vert{} \approx 0.000000$$

---

## 4. Simulasi Kasus Batas (Manual Trace)

| Skenario Uji | Input $(a, b, n)$ | Kondisi yang Terpicu | Keluaran / Status |
| :--- | :---: | :--- | :--- |
| **`n = 0` (Non-positif)** | $(0, 8, 0)$ | `n <= 0` bernilai `BENAR` | Program berhenti sebelum menghitung `h = (8-0)/0`. Status: `ERROR: Jumlah sub-interval harus > 0`. |
| **`n = 5` (Ganjil pada Simpson)** | $(0, 8, 5)$ | `n MOD 2 != 0` bernilai `BENAR` | Trapesium tetap berjalan normal dengan $h = 1.6$; Simpson dikembalikan sebagai `NULL` dengan pesan `ERROR: Aturan Simpson 1/3 membutuhkan n genap`. |
| **`a > b` (Batas Terbalik)** | $(8, 0, 4)$ | `a > b` bernilai `BENAR` | Ditolak di awal untuk mencegah nilai $h$ negatif dan hasil akumulasi terbalik. Status: `ERROR: Batas bawah lebih besar dari batas atas`. |

---

## 5. Kesimpulan Singkat Penelusuran
Melalui *trace table* manual untuk $n = 4$, hasil perhitungan tangan cocok 100% dengan keluaran skrip Python pada Moda 1 (`Trapesium = 232.0`, `Simpson = 229.333333`). Hal ini memverifikasi bahwa logika bobot, urutan iterasi, dan validasi kasus batas sudah tepat.
