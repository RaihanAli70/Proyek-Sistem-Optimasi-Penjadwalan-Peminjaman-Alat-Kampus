# Sistem Optimasi Penjadwalan Peminjaman Alat Kampus

### Berbasis Algoritma Merge Sort, Greedy Activity Selection, Bubble Sort, dan FCFS

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Algorithm](https://img.shields.io/badge/Algorithm-Merge_Sort_%2B_Greedy-00C853?style=for-the-badge)
![Benchmark](https://img.shields.io/badge/Benchmark-210_Experiments-blue?style=for-the-badge)
![Test Cases](https://img.shields.io/badge/Test_Cases-7%2F7_PASSED-success?style=for-the-badge)

Program Studi Informatika — Universitas Pembangunan Jaya (2025/2026)  
Dosen Pengampu: **Riny Nurhajati, S.T., M.T.I.**

[Source Code Utama](./src/activity_selection_scheduler_revisi.py) • [Artikel Medium](https://medium.com/@alikharisma70/mengoptimalkan-peminjaman-inventaris-kampus-dengan-algoritma-greedy-dan-merge-sort-6d907c3e394b)

---

## 👥 Tim Pengembang dan Pembagian Peran

| No | Nama Lengkap | NIM | Peran dan Kontribusi Utama |
| :---: | :--- | :---: | :--- |
| 1 | Bayu Aji Dimas Prasetyo | `2025071001` | Implementasi kode Python, debugging, validasi, pengujian, penyusunan naskah ilmiah, dan dokumentasi proyek. |
| 2 | Raihan Ali Kharisma Sukarno | `2025071012` | Analisis studi kasus, pemodelan data, perancangan algoritma, analisis kompleksitas, dan publikasi proyek. |

---

## 1. Analisis Kasus dan Pemilihan Algoritma

### Latar Belakang

Unit Sarana dan Prasarana (Sarpras) maupun Laboratorium Program Studi Informatika memiliki alat inventaris terbatas, seperti kamera, proyektor, mikrofon, dan perangkat lainnya. Alat-alat tersebut sering diajukan untuk dipinjam oleh mahasiswa atau organisasi kampus pada waktu yang bersamaan.

Permasalahan muncul ketika beberapa pengajuan memiliki jadwal yang saling bertabrakan. Oleh karena itu, diperlukan sistem yang dapat menentukan jadwal peminjaman yang diterima tanpa menimbulkan konflik penggunaan barang.

### Problem Statement

Bagaimana menentukan kombinasi jadwal peminjaman yang dapat diterima secara maksimal dari sekumpulan pengajuan yang saling beririsan pada barang yang sama?

### Spesifikasi Sistem

- **Input:** Daftar pengajuan berisi ID, nama peminjam, jenis barang, waktu mulai, dan waktu selesai.
- **Output:** Daftar peminjaman diterima, daftar peminjaman ditolak, serta ringkasan hasil penjadwalan.
- **Batasan:** Satu barang tidak dapat digunakan oleh dua peminjam pada waktu yang bersamaan. Barang berbeda dapat dipinjam secara bersamaan.
- **Rentang waktu:** 00.00 sampai 24.00.

### Algoritma Utama

| Algoritma | Fungsi | Kompleksitas Waktu |
| :--- | :--- | :---: |
| Merge Sort | Mengurutkan pengajuan berdasarkan waktu selesai. | O(n log n) |
| Greedy Activity Selection | Memilih jadwal yang tidak bertabrakan dengan mengambil aktivitas yang selesai paling awal. | O(n) setelah pengurutan |

Merge Sort dipilih karena memiliki kompleksitas waktu O(n log n) pada kondisi best, average, dan worst case. Greedy Activity Selection digunakan untuk memilih sebanyak mungkin aktivitas yang tidak saling bertabrakan dalam permasalahan penjadwalan interval tanpa bobot prioritas.

---

## 2. Arsitektur Sistem dan Alur Algoritma

Sistem menjalankan proses penjadwalan melalui tahapan berikut:

1. Menerima daftar pengajuan peminjaman.
2. Memvalidasi kelengkapan dan format data.
3. Mengelompokkan pengajuan berdasarkan jenis barang.
4. Mengurutkan pengajuan berdasarkan waktu selesai menggunakan Merge Sort.
5. Memilih jadwal menggunakan Greedy Activity Selection.
6. Menampilkan daftar peminjaman yang diterima dan ditolak.

### Pseudocode

```text
START
    INPUT daftar_peminjaman

    VALIDASI data peminjaman
    KELOMPOKKAN berdasarkan jenis barang

    FOR setiap barang:
        data_urut = MergeSort(data_barang)
        waktu_terakhir = -1

        FOR setiap aktivitas:
            IF waktu_mulai >= waktu_terakhir:
                TAMBAHKAN ke daftar diterima
                waktu_terakhir = waktu_selesai
            ELSE:
                TAMBAHKAN ke daftar ditolak
            END IF
        END FOR
    END FOR

    TAMPILKAN hasil penjadwalan
END
```

---

## 3. Dataset Simulasi Utama

Pengujian utama menggunakan tujuh pengajuan peminjaman yang terdiri dari dua jenis barang, yaitu Kamera dan Proyektor.

| ID | Peminjam | Barang | Jadwal | Keputusan |
| :---: | :--- | :--- | :---: | :---: |
| P01 | Ali | Kamera | 08.00–10.00 | Diterima |
| P02 | Budi | Kamera | 09.00–11.00 | Ditolak |
| P03 | Citra | Kamera | 10.00–12.00 | Diterima |
| P04 | Dimas | Kamera | 12.00–14.00 | Diterima |
| P05 | Eka | Kamera | 11.00–13.00 | Ditolak |
| P06 | Fajar | Proyektor | 08.00–10.00 | Diterima |
| P07 | Gina | Proyektor | 10.00–12.00 | Diterima |

**Hasil simulasi:** 5 dari 7 pengajuan berhasil dijadwalkan tanpa konflik waktu.

Pengelompokan berdasarkan jenis barang memungkinkan kamera dan proyektor digunakan secara bersamaan karena keduanya merupakan inventaris yang berbeda.

---

## 4. Trace dan Analisis Kompleksitas

### Trace Kelompok Kamera

Urutan awal berdasarkan waktu selesai:

```text
P01(10), P02(11), P03(12), P04(14), P05(13)
```

Setelah Merge Sort:

```text
P01(10) → P02(11) → P03(12) → P05(13) → P04(14)
```

Proses seleksi Greedy:

```text
P01 diterima
P02 ditolak
P03 diterima
P05 ditolak
P04 diterima
```

Hasil akhir kelompok Kamera adalah tiga jadwal diterima dan dua jadwal ditolak.

### Analisis Kompleksitas

| Komponen | Kompleksitas Waktu | Kompleksitas Ruang |
| :--- | :---: | :---: |
| Merge Sort | O(n log n) | O(n) |
| Greedy Activity Selection | O(n) | O(n) |
| Total Sistem | O(n log n) | O(n) |

Kompleksitas total didominasi oleh proses pengurutan menggunakan Merge Sort.

---

## 5. Pengujian Fungsional dan Validasi

Pengujian fungsional awal dilakukan menggunakan tujuh test case.

| ID | Skenario | Hasil |
| :---: | :--- | :---: |
| TC01 | Semua jadwal tidak bertabrakan | PASS |
| TC02 | Jadwal memiliki konflik | PASS |
| TC03 | Waktu mulai sama dengan waktu selesai | PASS |
| TC04 | Data peminjaman kosong | PASS |
| TC05 | Waktu mulai lebih besar dari waktu selesai | PASS |
| TC06 | Barang berbeda pada waktu yang sama | PASS |
| TC07 | Waktu selesai melebihi batas 24 jam | PASS |

**Hasil pengujian fungsional: 7/7 PASS.**

Selain pengujian tersebut, pengujian otomatis pada notebook utama juga telah berhasil dijalankan dengan hasil 12/12 pengujian lulus.

### Pengujian Tambahan

Untuk mendukung eksperimen perbandingan algoritma, dibuat pengujian tambahan pada tiga implementasi:

- Merge Sort
- Bubble Sort
- First Come First Served (FCFS)

Pengujian dijalankan menggunakan:

```bash
python -m pytest tests/test_scheduler.py -v
```

Hasil pengujian:

```text
test_merge_sort PASSED
test_bubble_sort PASSED
test_fcfs PASSED

3 passed
```

Pengujian tambahan ini merupakan pengujian terpisah dari pengujian awal pada notebook utama.

---

## 6. Implementasi Algoritma Pembanding

Selain algoritma utama Merge Sort dan Greedy Activity Selection, proyek ini menambahkan dua metode pembanding.

### Bubble Sort + Greedy Activity Selection

Bubble Sort digunakan untuk mengurutkan pengajuan berdasarkan waktu selesai. Setelah pengurutan, data diproses menggunakan prosedur Greedy Activity Selection yang sama dengan algoritma utama.

Tujuan implementasi ini adalah membandingkan pengaruh algoritma pengurutan terhadap waktu eksekusi dan hasil seleksi jadwal.

### First Come First Served (FCFS)

FCFS memproses pengajuan berdasarkan urutan kedatangan. Pengajuan diterima apabila tidak bertabrakan dengan jadwal yang sudah diterima sebelumnya.

FCFS digunakan sebagai metode pembanding yang memiliki strategi penjadwalan berbeda dari Greedy Activity Selection.

---

## 7. Dataset Generator

Untuk menghasilkan data eksperimen dalam jumlah lebih besar, dibuat program generator dataset pada:

```text
datasets/generator.py
```

Generator menghasilkan data peminjaman secara otomatis dengan atribut:

- ID pengajuan.
- Nama peminjam.
- Jenis barang.
- Waktu mulai.
- Waktu selesai.

Dataset dibuat menggunakan seed agar proses pembangkitan data dapat direproduksi.

Contoh menjalankan generator:

```bash
python datasets/generator.py
```

---

## 8. Benchmark dan Eksperimen

Eksperimen dilakukan untuk membandingkan waktu eksekusi dan hasil penjadwalan dari tiga metode:

1. Merge Sort + Greedy Activity Selection.
2. Bubble Sort + Greedy Activity Selection.
3. First Come First Served (FCFS).

### Ukuran Dataset

| Ukuran Dataset | Jumlah Pengulangan |
| :---: | :---: |
| 10 | 30 |
| 50 | 30 |
| 100 | 30 |
| 250 | 30 |
| 500 | 30 |
| 750 | 30 |
| 1000 | 30 |

Total eksperimen yang dilakukan adalah **210 pengulangan**.

Setiap pengulangan menggunakan dataset yang sama untuk ketiga metode agar perbandingan dilakukan pada input yang setara.

### Metode Pengukuran

Pengukuran waktu eksekusi menggunakan fungsi `time.perf_counter()` dari Python.

Pengukuran mencakup proses pengelompokan berdasarkan jenis barang dan proses penjadwalan masing-masing metode. Pada Merge Sort dan Bubble Sort, pengukuran mencakup pengurutan serta seleksi Greedy. Pada FCFS, pengukuran mencakup proses seleksi berdasarkan urutan pengajuan.

Dengan demikian, hasil benchmark merupakan perbandingan waktu proses keseluruhan metode penjadwalan, bukan hanya waktu pengurutan.

### File Benchmark

Script benchmark:

```text
experiments/benchmark.py
```

Hasil eksperimen:

```text
results/benchmark_results.csv
```

CSV menyimpan ukuran dataset, nomor pengulangan, seed, waktu eksekusi, serta jumlah pengajuan diterima dan ditolak untuk setiap metode.

---

## 9. Visualisasi Hasil Benchmark

Hasil benchmark divisualisasikan menggunakan Matplotlib. Terdapat tiga grafik yang dihasilkan.

### Perbandingan Waktu Eksekusi

![Perbandingan Waktu Eksekusi](./figures/perbandingan_waktu.png)

Grafik menunjukkan perubahan waktu eksekusi ketiga metode seiring bertambahnya ukuran dataset. Pada pengujian ini, Bubble Sort menunjukkan peningkatan waktu yang lebih besar pada dataset berukuran besar dibandingkan Merge Sort. FCFS memiliki waktu eksekusi paling rendah dalam eksperimen ini.

### Perbandingan Jumlah Peminjaman Diterima

![Perbandingan Jumlah Peminjaman](./figures/perbandingan_peminjaman.png)

Merge Sort + Greedy dan Bubble Sort + Greedy menghasilkan jumlah peminjaman diterima yang sama karena menggunakan strategi seleksi Greedy yang sama. FCFS dapat menghasilkan jumlah penerimaan berbeda karena menggunakan urutan pengajuan berdasarkan kedatangan.

### Persentase Peminjaman Diterima

![Persentase Peminjaman Diterima](./figures/persentase_peminjaman.png)

Grafik menunjukkan persentase pengajuan yang berhasil diterima pada setiap ukuran dataset. Hasil ini digunakan untuk membandingkan tingkat penerimaan dari masing-masing metode.

**Catatan:** Hasil waktu eksekusi dapat berbeda bergantung pada spesifikasi perangkat, kondisi sistem, dan lingkungan Python yang digunakan.

---

## 10. Struktur Repository

Struktur proyek saat ini:

```text
Proyek-Sistem-Optimasi-Penjadwalan-Peminjaman-Alat-Kampus/
│
├── datasets/
│   └── generator.py
│
├── experiments/
│   ├── benchmark.py
│   └── plot_results.py
│
├── figures/
│   ├── perbandingan_waktu.png
│   ├── perbandingan_peminjaman.png
│   └── persentase_peminjaman.png
│
├── results/
│   ├── README.md
│   └── benchmark_results.csv
│
├── src/
│   ├── __init__.py
│   ├── activity_selection_scheduler.py
│   ├── merge_sort.py
│   ├── bubble_sort.py
│   └── fcfs.py
│
├── tests/
│   └── test_scheduler.py
│
└── README.md
```

---

## 11. Cara Menjalankan Program

### Persyaratan

- Python 3.x
- Matplotlib untuk visualisasi benchmark
- Pytest untuk pengujian otomatis tambahan

### Instalasi Library

```bash
python -m pip install matplotlib pytest
```

### Menjalankan Program Utama

```bash
python src/activity_selection_scheduler.py
```

### Menjalankan Dataset Generator

```bash
python datasets/generator.py
```

### Menjalankan Benchmark

```bash
python experiments/benchmark.py
```

### Membuat Grafik Benchmark

```bash
python experiments/plot_results.py
```

### Menjalankan Pengujian Tambahan

```bash
python -m pytest tests/test_scheduler.py -v
```

---

## 12. Keterbatasan dan Pengembangan

Sistem saat ini menggunakan pendekatan penjadwalan interval tanpa bobot prioritas. Setiap pengajuan dianggap memiliki tingkat kepentingan yang sama.

Sistem juga masih berjalan sebagai program Python dan belum terhubung dengan basis data persisten secara real-time.

Pengembangan berikutnya dapat mencakup integrasi basis data, sistem autentikasi pengguna, pengelolaan inventaris, serta penambahan prioritas peminjaman berdasarkan kebutuhan operasional kampus.

---

## Penutup

Proyek ini mengimplementasikan algoritma Merge Sort dan Greedy Activity Selection untuk menyelesaikan permasalahan penjadwalan peminjaman alat inventaris kampus.

Melalui implementasi algoritma pembanding, pengujian fungsional, dataset generator, dan benchmark, proyek ini juga mengevaluasi waktu eksekusi serta hasil penerimaan jadwal dari beberapa metode penjadwalan.

Hasil eksperimen diharapkan dapat memberikan gambaran mengenai karakteristik dan perbedaan kinerja masing-masing metode dalam menangani data peminjaman dengan ukuran yang bervariasi.

