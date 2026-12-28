# LAPORAN PROYEK UAS KALKULUS (TI0103)
**Semester 1 — Program Studi Teknik Informatika, STMIK Antar Bangsa**

---

## 1. Judul & Identitas

* **Judul Proyek Utama:** Estimasi Akumulasi Konsumsi Bandwidth Server Menggunakan Metode Integrasi Numerik Trapesium dan Simpson 1/3 (Topik T1), dilengkapi Arsip Eksplorasi Opsional (T2–T4).
* **Nama Mahasiswa:** `[Isi Nama Lengkap]`
* **NIM:** `[Isi NIM]`
* **Program Studi:** Teknik Informatika (Semester 1)
* **Skema Kerja:** Skema A — Perorangan (Jalur Mandiri)
* **Moda Pengerjaan:** Moda 1 — Kode / Notebook Komputasi (Python / Google Colab)
* **Repositori / Struktur Berkas:** `NIM_Nama_UASKalkulus/moda1_kode/proyek_t1_integrasi.py` (serta arsip opsional di `arsip_opsional/t2/`, `t3/`, `t4/`).

### Pernyataan Penggunaan AI
Dalam penyusunan proyek ini, saya menggunakan asisten AI sebagai **teman diskusi konsep, penyusun kerangka kode Python awal, serta pemeriksa keterbacaan laporan**. Seluruh rumus matematis, logika percabangan kasus batas, variasi parameter, dan interpretasi pola telah diverifikasi secara mandiri dengan menjalankan skrip Python serta membandingkan hasil numerik dengan perhitungan analitis manual.

---

## 2. Masalah & Abstraksi

### 2.1 Studi Kasus Utama (T1 — Integrasi Numerik)
Sebuah server mencatat laju konsumsi *bandwidth* (dalam satuan Mbps) sepanjang jam operasional dari $t = 0$ sampai $t = 8$ jam. Untuk mengetahui **total akumulasi konsumsi *bandwidth*** selama rentang waktu tersebut, diperlukan perhitungan luas di bawah kurva laju terhadap waktu (integral tentu).

### 2.2 Model Matematis & Variabel
* **Fungsi Model:**
  $$f(t) = 0.5t^2 + 2t + 10$$
* **Integral Analitis (Nilai Eksak) pada $[a, b] = [0, 8]$:**
  $$F(t) = \frac{0.5}{3}t^3 + t^2 + 10t$$
  $$\int_{0}^{8} f(t)\,dt = F(8) - F(0) = \frac{0.5}{3}(512) + 64 + 80 \approx 229.333333$$
* **Variabel Input:** batas bawah $a$, batas atas $b$, dan jumlah sub-interval $n$ ($n \in \{4, 8, 16\}$).
* **Variabel Output:** nilai hampiran Metode Trapesium, nilai hampiran Metode Simpson 1/3, galat absolut terhadap nilai eksak, dan status validasi kasus batas.

### 2.3 Asumsi Penyederhanaan
1. Trafik jaringan dimodelkan sebagai fungsi kuadrat kontinu (mengabaikan lonjakan mikro/*burst* sesaat dalam hitungan milidetik).
2. Seluruh sub-interval pada metode komposit memiliki lebar seragam $h = \frac{b - a}{n}$.

---

## 3. Dekomposisi & Algoritma

### 3.1 Dekomposisi Masalah
Masalah utama dipecah menjadi enam sub-tugas independen agar mudah diuji dan dijelaskan:
1. **Validasi Input & Kasus Batas:** memeriksa batas `NaN`/`Inf`, $a > b$, $n \le 0$, serta syarat $n$ genap khusus aturan Simpson 1/3.
2. **Evaluasi Fungsi:** menghitung $f(t)$ pada titik simpul $t_i = a + i \cdot h$.
3. **Integrasi Metode Trapesium Komposit:** menjumlahkan ujung dengan bobot $0.5$ dan titik dalam dengan bobot $1$, lalu dikalikan $h$.
4. **Integrasi Metode Simpson 1/3 Komposit:** menjumlahkan ujung dengan bobot $1$, indeks ganjil dengan bobot $4$, indeks genap dengan bobot $2$, lalu dikalikan $\frac{h}{3}$.
5. **Analisis Galat:** membandingkan setiap hampiran numerik terhadap nilai analitis eksak.
6. **Visualisasi Opsional:** memplot penurunan galat pada skala logaritmik terhadap $n$.

### 3.2 Pseudocode / Alur Algoritma Baku
```text
MULAI
  INPUT a, b, n
  JIKA (a atau b adalah NaN/Inf) ATAU (a > b) ATAU (n <= 0) MAKA
      KEMBALIKAN (None, pesan_error)
  SELESAI JIKA

  h = (b - a) / n

  // Metode Trapesium
  total_trap = 0.5 * (f(a) + f(b))
  UNTUK i = 1 SAMPAI n - 1:
      total_trap = total_trap + f(a + i * h)
  hasil_trap = total_trap * h

  // Metode Simpson 1/3
  JIKA n MOD 2 != 0 MAKA
      KEMBALIKAN (None, "Aturan Simpson membutuhkan n genap")
  SELESAI JIKA
  total_simp = f(a) + f(b)
  UNTUK i = 1 SAMPAI n - 1:
      koef = 4 JIKA (i MOD 2 == 1) LAINNYA 2
      total_simp = total_simp + koef * f(a + i * h)
  hasil_simp = (h / 3) * total_simp

  TAMPILKAN hasil, galat terhadap nilai eksak, dan status
SELESAI
```

### 3.3 Penanganan Kasus Batas
* **`n = 0` atau `n < 0`:** ditolak oleh fungsi validasi dengan pesan jelas sebelum terjadi pembagian dengan nol pada $h = \frac{b-a}{n}$.
* **`n` ganjil pada Simpson (contoh `n = 5`):** ditolak karena aturan Simpson 1/3 membagi interval menjadi pasangan sub-interval.
* **`a > b` (contoh `a = 8, b = 0`):** ditolak untuk mencegah interval terbalik yang menghasilkan tanda akumulasi negatif.

---

## 4. Hasil & Pengenalan Pola

### 4.1 Tabel Hasil Perhitungan T1 ($a = 0, b = 8$, Nilai Eksak = $229.333333$)

| $n$ | Lebar $h$ | Trapesium | Galat Trapesium | Simpson 1/3 | Galat Simpson | Status |
|---:|---:|---:|---:|---:|---:|:---:|
| 4 | 2.0 | 232.000000 | $2.666667$ | 229.333333 | $\approx 0$ | OK / OK |
| 8 | 1.0 | 230.000000 | $0.666667$ | 229.333333 | $\approx 0$ | OK / OK |
| 16 | 0.5 | 229.500000 | $0.166667$ | 229.333333 | $\approx 0$ | OK / OK |

### 4.2 Hasil Uji Kasus Batas T1

| Kasus Uji | Hasil Program | Pesan Validasi |
|:---|:---:|:---|
| `n = 0` (Trapesium) | `None` | `Jumlah sub-interval n=0 harus lebih besar dari 0.` |
| `n = 5` ganjil (Simpson) | `None` | `Aturan Simpson 1/3 membutuhkan n genap, diterima n=5.` |
| `a > b` (Trapesium) | `None` | `Batas bawah (a=8.0) lebih besar dari batas atas (b=0.0).` |

### 4.3 Pengenalan Pola (Pattern Recognition)
* **Pola Galat Trapesium:** setiap kali $n$ digandakan ($4 \to 8 \to 16$), lebar langkah $h$ berkurang setengah dan galat turun menjadi **seperempatnya** ($2.6667 \to 0.6667 \to 0.1667$). Ini sesuai teori galat Trapesium orde $O(h^2)$.
* **Pola Metode Simpson 1/3:** galat mendekati nol pada semua variasi $n$ genap karena metode Simpson menggunakan interpolasi parabola yang secara matematis **eksak** untuk polinomial derajat $\le 3$.
* **Lampiran Grafik:** skrip menghasilkan berkas `grafik_t1_galat.png` (skala logaritmik) yang memperlihatkan kurva galat Trapesium menurun linear pada skala log-log terhadap $n$.

### 4.4 Ringkasan Arsip Eksplorasi Opsional (T2–T4)
Sebagai pengayaan mandiri, tiga topik lain juga telah diimplementasikan pada folder `arsip_opsional/`:
1. **T2 — Penjelajah Fungsi (`proyek_t2_penjelajah_fungsi.py`):** membandingkan fungsi waktu respons mulus $f_{\text{mulus}}(x) = 0.0002x^2 + 0.01x + 0.5$ dengan fungsi diskontinu $g_{\text{disk}}(x) = \frac{20}{100-x} + 1$. Saat $x \to 100^-$, nilai melonjak ke $+\infty$; saat $x \to 100^+$, turun ke $-\infty$. Kasus batas `x = 100` (pembagian nol) dan `NaN` ditangani dengan *guard clause*.
2. **T3 — Optimasi Sederhana (`proyek_t3_optimasi.py`):** meminimalkan biaya operasional $C(x) = 2x^2 - 24x + 150 + \frac{k}{x}$ pada domain $[1, 20]$ menggunakan pencarian akar *bisection* untuk $C'(x) = 0$ serta uji turunan kedua $C''(x) > 0$. Kenaikan penalti $k \in \{100, 200, 400\}$ menggeser titik alokasi optimum $x_{\text{opt}}$ ke kanan.
3. **T4 — Pemetaan Batas Data (`proyek_t4_batas_data.py`):** memetakan suhu server menggunakan pertidaksamaan nilai mutlak $|T - 55| \le 15$ (zona `AMAN`, skor $0\text{--}50$) dan $15 < |T - 55| \le 25$ (zona `PERINGATAN`, skor $50\text{--}100$), serta menolak input `NaN` dan suhu di bawah nol absolut ($-273.15^\circ\text{C}$).

---

## 5. Keterbatasan & Refleksi

### 5.1 Keterbatasan Model Saat Ini
* Pada **T1**, fungsi yang dipilih adalah polinomial derajat 2 sehingga keunggulan galat Simpson 1/3 terlihat terlalu ideal ($\approx 0$). Untuk fungsi non-polinomial (seperti $\sin(t)$ atau $e^t$), galat Simpson tetap akan muncul meskipun jauh lebih kecil daripada Trapesium.
* Model masih mengasumsikan lebar interval seragam dan tidak menerima data log CSV secara langsung.
* Pada arsip **T3**, solusi optimum $x_{\text{opt}}$ masih berupa bilangan riil kontinu, padahal pada implementasi nyata alokasi server biasanya berupa bilangan bulat.

### 5.2 Kendala & Pelajaran Utama
* **Kendala:** memastikan validasi kasus batas (seperti `n` ganjil pada Simpson atau pembagian nol pada T2) tidak membuat program berhenti mendadak (*crash*) tanpa penjelasan.
* **Pelajaran Utama:** penerapan empat pilar *Computational Thinking* (Dekomposisi, Abstraksi, Pengenalan Pola, dan Algoritma) membuat penerjemahan konsep kalkulus ke kode Python menjadi terstruktur, mudah diverifikasi dengan perhitungan manual, dan mudah dipertanggungjawabkan saat sesi tanya jawab.
