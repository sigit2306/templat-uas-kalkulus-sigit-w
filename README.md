# Templat Proyek UAS Kalkulus (TI0103) — Versi Adaptif Semester 1

Templat ini disederhanakan agar mudah digunakan oleh mahasiswa Semester 1 dengan berbagai kondisi akses perangkat (PC/laptop/lab maupun tanpa PC).

## Cara Menggunakan Templat Ini

1. **Pilih Skema Kerja:**
   - **Skema A (Perorangan — disarankan):** Dikerjakan mandiri.
   - **Skema B (Berpasangan — maks. 2 orang):** Atas kesepakatan sendiri dengan pembagian tugas yang jelas.

2. **Pilih Moda Sesuai Akses Perangkat Anda:**
   - **Moda 1 (`moda1_kode/`):** Bagi mahasiswa yang memiliki akses PC/laptop, lab komputer, atau Google Colab.
   - **Moda 2 (`moda2_algoritma_trace/`):** Bagi mahasiswa yang sangat terbatas akses PC/laptop maupun lab komputer.

3. **Pilih 1 Topik Proyek (T1–T4):**
   - **T1:** Integrasi Numerik (Metode Trapesium & Simpson)
   - **T2:** Penjelajah Fungsi (Limit, Kontinuitas & Turunan)
   - **T3:** Optimasi Sederhana (Titik Kritis & Nilai Ekstrim)
   - **T4:** Pemetaan Batas Data (Domain, Range & Pertidaksamaan)

4. **Isi Laporan Singkat (`laporan/LAPORAN_TEMPLAT.md`):**
   - Tulis laporan 3–5 halaman (4–6 halaman untuk pasangan) lalu simpan/ekspor sebagai `LAPORAN_UAS.pdf`.
   - Pastikan **4 Pilar Computational Thinking** (Dekomposisi, Abstraksi, Pengenalan Pola, Algoritma) tertulis jelas.

5. **Kumpulkan Berkas:**
   - Kumpulkan hanya folder moda yang Anda pilih + `LAPORAN_UAS.pdf` dalam satu folder/arsip bernama `NIM_Nama_UASKalkulus`.


# Portofolio Kalkulus (TI0103) & Proyek UAS

**Nama:** [Nama Mahasiswa]
**NIM:** [NIM]
**Kelas / Program Studi:** [Kelas] / Teknik Informatika, STMIK Antar Bangsa
**Tenggat UAS:** 23 Januari 2027

## Deskripsi
Repositori ini berisi paket proyek akhir (UAS) berbasis Computational Thinking sekaligus portofolio skrip komputasi Kalkulus selama satu semester (Sub-CPMK 4.2) menggunakan Python, SymPy, dan Matplotlib[cite: 1, 17, 21].

* **Proyek Inti UAS yang Diajukan:** Topik **T1 (Integrasi Numerik: Metode Trapesium & Simpson)** pada **Moda 1 (Python/Colab)**, skema perorangan.
* **Arsip Pendukung & Cadangan:** Implementasi Python topik T2 sampai T4, dokumen *trace* manual (Moda 2), serta portofolio skrip Pertemuan 10 sampai 14[cite: 1, 20].

## Struktur Repositori
```text
NIM_Nama_UASKalkulus/
├── .gitignore
├── README.md
├── moda1_kode/                        # Proyek Inti UAS (T1)
│   ├── proyek_t1_integrasi.py
│   ├── grafik_t1_galat.png
│   └── requirements.txt
├── moda2_algoritma_trace/             # Cadangan & Trace Manual UAS
│   ├── algoritma_trace_T1.md
│   └── arsip_trace_T2_T4.md
├── arsip_opsional/                    # Implementasi Python T2 sampai T4
│   ├── t2/proyek_t2_penjelajah_fungsi.py
│   ├── t3/proyek_t3_optimasi.py
│   └── t4/proyek_t4_batas_data.py
├── portofolio_pertemuan10_14/         # Portofolio Pertemuan 15 Kalkulus
│   ├── pertemuan10_riemann.py
│   ├── pertemuan11_substitusi.py
│   ├── pertemuan12_luas_daerah.py
│   ├── pertemuan13_trapesium.py
│   ├── pertemuan14_simpson.py
│   ├── visualisasi_grafik.py
│   └── gambar_visualisasi/
└── laporan/
    └── LAPORAN_UAS.md
