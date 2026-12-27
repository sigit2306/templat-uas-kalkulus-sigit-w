# Lembar Kerja Algoritma & Penelusuran Langkah (Moda 2)

> **Catatan:** Lembar kerja ini digunakan bagi mahasiswa yang sangat terbatas akses PC/laptop maupun laboratorium komputer. Anda dapat mengisinya menggunakan dokumen teks/Word atau menyalin format tabel ini dengan tulisan tangan yang rapi lalu memindainya/memfotonya ke format PDF (`algoritma_trace.pdf`).

---

## Identitas Mahasiswa
- **Nama / NIM:** [..]
- **Skema Kerja:** [Perorangan / Berpasangan]
- **Topik Pilihan:** [T1 / T2 / T3 / T4]
- **Judul Studi Kasus:** [..]

---

## 1. Abstraksi (Model & Asumsi)
- **Masalah Nyata yang Dipilih:** [Jelaskan dalam 2–3 kalimat]
- **Fungsi Matematis ($f(x)$ atau $f(t)$):** [Tuliskan rumus fungsi]
- **Variabel Input & Output:**
  - Input: [misal: batas bawah $a$, batas atas $b$, jumlah langkah $n$]
  - Output: [misal: nilai hampiran luas/akumulasi dan galat]
- **Asumsi Penyederhanaan:** [misal: laju data diasumsikan kontinu selama jam pengamatan]

---

## 2. Dekomposisi Masalah
Pecah penyelesaian masalah Anda menjadi 3–4 sub-tugas kecil:
1. **Tahap Input & Validasi:** [..]
2. **Tahap Perhitungan Inti:** [..]
3. **Tahap Pengecekan Kasus Batas:** [..]
4. **Tahap Evaluasi & Perbandingan Hasil:** [..]

---

## 3. Algoritma Penyelesaian (Langkah Baku / Pseudocode)
Tuliskan urutan langkah logis dari `MULAI` sampai `SELESAI` (termasuk aturan `JIKA ... MAKA ...` untuk kasus batas):

```text
MULAI
1. Baca input: [..]
2. JIKA [kondisi kasus batas 1, misal n <= 0] MAKA
      Tampilkan pesan "Input tidak valid" dan BERHENTI
3. Hitung langkah awal: [..]
4. ULANGI untuk setiap langkah i dari ... sampai ...:
      a. [..]
      b. [..]
5. Hitung hasil akhir: [..]
6. Tampilkan hasil
SELESAI
```

---

## 4. Tabel Penelusuran Langkah (*Trace Table*)
Lakukan penelusuran langkah demi langkah secara manual untuk membuktikan algoritma Anda berjalan benar.

### A. Penelusuran Kasus Normal (Contoh untuk $n = 4$)
| Langkah / Iterasi ($i$) | Nilai $x_i$ | Nilai Fungsi $f(x_i)$ | Nilai Akumulasi Sementara | Keterangan |
| :---: | :---: | :---: | :---: | :--- |
| 0 | [..] | [..] | [..] | Titik awal |
| 1 | [..] | [..] | [..] | [..] |
| 2 | [..] | [..] | [..] | [..] |
| 3 | [..] | [..] | [..] | [..] |
| 4 | [..] | [..] | [..] | Titik akhir |

### B. Ringkasan Perbandingan 3 Variasi Parameter (Pengenalan Pola)
| Variasi Parameter (misal nilai $n$ atau titik $x$) | Hasil Metode / Hampiran | Nilai Analitis / Acuan | Selisih / Galat | Pola Perubahan yang Diamati |
| :---: | :---: | :---: | :---: | :--- |
| Variasi 1: [..] | [..] | [..] | [..] | [..] |
| Variasi 2: [..] | [..] | [..] | [..] | [..] |
| Variasi 3: [..] | [..] | [..] | [..] | [..] |

---

## 5. Simulasi Uji Kasus Batas (*Edge Cases*)
| No | Input Uji Kasus Batas | Langkah Algoritma yang Terpicu | Keluaran / Respons Algoritma | Status |
| :---: | :--- | :--- | :--- | :---: |
| 1 | [misal: $n = 0$ atau pembagi $= 0$] | [Langkah ke-2: kondisi JIKA terpenuhi] | [Pesan error: input tidak valid] | Sesuai |
| 2 | [misal: batas $a > b$ atau $n$ ganjil] | [..] | [..] | Sesuai |
