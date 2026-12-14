# Benchmark Results

## 1. Deskripsi

Folder ini menyimpan hasil eksperimen perbandingan algoritma penjadwalan peminjaman alat kampus.

Eksperimen dilakukan untuk membandingkan tiga metode:
- Merge Sort + Greedy Activity Selection
- Bubble Sort + Greedy Activity Selection
- First Come First Served (FCFS)

## 2. Dataset Eksperimen

Dataset dibuat secara otomatis menggunakan program `datasets/generator.py`.

Ukuran dataset yang digunakan:
- 10 data
- 50 data
- 100 data
- 250 data
- 500 data
- 750 data
- 1000 data

Setiap ukuran dataset diuji sebanyak 30 kali dengan seed yang berbeda, mulai dari 42 sampai 71.

Total eksperimen menghasilkan 210 baris data.

## 3. File Hasil

File `benchmark_results.csv` berisi hasil pengukuran setiap eksperimen.

Kolom yang tersedia meliputi:
- ukuran_dataset: jumlah data peminjaman.
- pengulangan: nomor pengujian.
- seed: nilai seed generator.
- waktu_merge_sort: waktu eksekusi Merge Sort dan Greedy.
- diterima_merge_sort: jumlah peminjaman yang diterima.
- ditolak_merge_sort: jumlah peminjaman yang ditolak.
- waktu_bubble_sort: waktu eksekusi Bubble Sort dan Greedy.
- diterima_bubble_sort: jumlah peminjaman yang diterima.
- ditolak_bubble_sort: jumlah peminjaman yang ditolak.
- waktu_fcfs: waktu eksekusi FCFS.
- diterima_fcfs: jumlah peminjaman yang diterima.
- ditolak_fcfs: jumlah peminjaman yang ditolak.

## 4. Metode Pengukuran

Waktu eksekusi diukur menggunakan `time.perf_counter()`.

Ketiga metode menggunakan dataset yang sama pada setiap pengulangan. Pengukuran dilakukan sebanyak 30 kali untuk setiap ukuran dataset.

Merge Sort dan Bubble Sort menggunakan prosedur Greedy Activity Selection yang sama. FCFS digunakan sebagai metode pembanding berdasarkan urutan kedatangan peminjaman.

## 5. Catatan

Hasil pengukuran waktu dapat berbeda tergantung pada spesifikasi perangkat keras, kondisi sistem, dan lingkungan Python yang digunakan.

Data CSV merupakan hasil eksperimen aktual yang dihasilkan melalui program `experiments/benchmark.py`.

File ini digunakan sebagai dasar analisis performa dan pembuatan grafik penelitian.
