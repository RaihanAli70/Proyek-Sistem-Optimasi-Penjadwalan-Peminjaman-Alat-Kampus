<div align="center">

# 📅 Sistem Optimasi Penjadwalan Peminjaman Alat Kampus
### Berbasis Algoritma *Merge Sort* & *Activity Selection* (Greedy)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Algorithm](https://img.shields.io/badge/Algorithm-Merge_Sort_%2B_Greedy-00C853?style=for-the-badge)
![Time Complexity](https://img.shields.io/badge/Time_Complexity-O(n_log_n)-FF6D00?style=for-the-badge)
![Space Complexity](https://img.shields.io/badge/Space_Complexity-O(n)-2979FF?style=for-the-badge)
![Status](https://img.shields.io/badge/Test_Cases-7%2F7_PASSED-success?style=for-the-badge)
  
Program Studi Informatika — Universitas Pembangunan Jaya (2025/2026)  
Dosen Pengampu: **Riny Nurhajati, S.T., M.T.I.**

[📄 Naskah Ilmiah (JITUS)](./Naskah_Ilmiah_JITUS_INF203_Bayu_Ali.docx) • [💻 Source Code Python](./activity_selection_scheduler.py) • [✍️ Artikel Medium](https://medium.com/@alikharisma70/mengoptimalkan-peminjaman-inventaris-kampus-dengan-algoritma-greedy-dan-merge-sort-6d907c3e394b) • [💼 Portofolio LinkedIn](#)

</div>

---

## 👥 Tim Pengembang & Pembagian Peran

| No | Nama Lengkap | NIM | Peran & Kontribusi Utama |
| :---: | :--- | :---: | :--- |
| **1** | **Bayu Aji Dimas Prasetyo** | `2025071001` | Implementasi kode Python (*debugging* & validasi), eksekusi skenario uji (`TC01–TC07`), penyusunan naskah ilmiah JITUS, dan dokumentasi GitHub. |
| **2** | **Raihan Ali Kharisma Sukarno** | `2025071012` | Analisis studi kasus & pemodelan data, perancangan algoritma *Merge Sort* & *Activity Selection*, analisis kompleksitas, serta penyusunan publikasi. |

---

## 📌 1. Analisis Kasus & Pemilihan Algoritma (D01–D03)

### 🎯 Latar Belakang & Problem Statement
Unit Sarana & Prasarana (Sarpras) maupun Laboratorium Program Studi Informatika memiliki alat inventaris terbatas (seperti **Kamera DSLR** dan **Proyektor**) yang sering diperebutkan oleh mahasiswa dan organisasi kampus di hari yang sama dengan jam yang saling bertabrakan. 

> **Problem Statement:** Bagaimana menentukan kombinasi jadwal peminjaman yang disetujui dari sekumpulan $n$ pengajuan yang saling beririsan pada barang yang sama, sehingga **jumlah peminjam yang terlayani menjadi maksimal** tanpa terjadi konflik jadwal?

### ⚙️ Spesifikasi & Batasan Sistem
* **Input:** Daftar pengajuan peminjaman berisi `ID`, `Nama Peminjam`, `Jenis Barang`, `Waktu Mulai`, dan `Waktu Selesai` (skala operasional `00.00 – 24.00`).
* **Output:** Daftar peminjaman diterima (optimal), daftar ditolak beserta alasannya, ringkasan per jenis barang, dan total peminjaman yang berhasil dijadwalkan.
* **Batasan:** Satu unit barang hanya bisa dipakai oleh satu peminjam dalam satu waktu (`mulai_baru >= selesai_sebelumnya`), sedangkan barang berbeda dapat dipinjam secara bersamaan.

### 🧠 Matriks Pemilihan Algoritma (D02)

| Sub-Masalah | Algoritma Terpilih | Fungsi dalam Solusi | Alternatif | Alasan Pemilihan |
| :--- | :--- | :--- | :--- | :--- |
| **Pengurutan Jadwal** | **Merge Sort** *(Divide & Conquer)* | Mengurutkan seluruh pengajuan berdasarkan waktu selesai dari paling awal ke paling akhir. | *Quick Sort / Bubble Sort* | Menjamin kompleksitas waktu stabil $O(n \log n)$ pada semua kasus (*best, average, worst*) tanpa bergantung pada kondisi awal data. |
| **Seleksi Jadwal Optimal** | **Activity Selection** *(Greedy)* | Memilih kombinasi jadwal terbanyak yang tidak bentrok dengan selalu mengambil jadwal yang selesai paling cepat. | *Brute Force* $O(2^n)$ | Memiliki sifat *greedy-choice property* (selesai paling cepat = sisa waktu terluas bagi peminjam berikutnya) dengan waktu linear $O(n)$ setelah diurutkan. |

---

## 🔀 2. Arsitektur Alur & Pseudocode (D03)

### Flowchart Sistem
```mermaid
flowchart TD
    A([Mulai]) --> B[/Input Daftar Pengajuan Peminjaman/]
    B --> C{Validasi Data & Jam?}
    C -- Tidak Valid / Kosong --> D[/Tampilkan Pesan Error & Tolak/]
    D --> Z([Selesai])
    C -- Valid --> E[Kelompokkan Pengajuan per Jenis Barang]
    E --> F[Urutkan Berdasarkan Waktu Selesai via Merge Sort]
    F --> G[Inisialisasi waktu_terakhir = -1]
    G --> H{Cek Tiap Pengajuan: mulai >= waktu_terakhir?}
    H -- Ya --> I[Masukkan ke Daftar Diterima & Update waktu_terakhir]
    H -- Tidak --> J[Masukkan ke Daftar Ditolak]
    I --> K{Masih Ada Pengajuan?}
    J --> K
    K -- Ya --> H
    K -- Tidak --> L[/Tampilkan Jadwal Diterima, Ditolak & Total ACC/]
    L --> Z
```

<details>
<summary><b>📜 Klik untuk melihat Pseudocode Lengkap</b></summary>

```text
START
  INPUT daftar_peminjaman
  IF daftar_peminjaman KOSONG THEN
      PRINT "Data peminjaman kosong."
      STOP
  VALIDASI kelengkapan atribut dan rentang waktu (0 <= mulai < selesai <= 24)
  KELOMPOKKAN peminjaman berdasarkan jenis barang

  FOR setiap barang DALAM kelompok_barang:
      data_urut <- MergeSort(daftar_peminjaman_barang, kunci = waktu_selesai)
      waktu_terakhir <- -1
      FOR setiap aktivitas DALAM data_urut:
          IF aktivitas.mulai >= waktu_terakhir THEN
              TAMBAHKAN aktivitas ke daftar_diterima
              waktu_terakhir <- aktivitas.selesai
          ELSE
              TAMBAHKAN aktivitas ke daftar_ditolak
          END IF
      END FOR
  END FOR

  TAMPILKAN jadwal diterima, jadwal ditolak, dan total diterima
END
```
</details>

---

## 📊 3. Dataset Simulasi & Hasil Eksekusi (D04–D05)

Pengujian utama dijalankan menggunakan 7 data simulasi peminjaman **Kamera** dan **Proyektor**:

| ID | Peminjam | Barang | Jam Pengajuan | Keputusan | Keterangan |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `P01` | Ali | Kamera | `08.00 – 10.00` | ✅ **Diterima** | Jadwal pertama dengan selesai paling awal |
| `P02` | Budi | Kamera | `09.00 – 11.00` | ❌ **Ditolak** | Bentrok dengan jadwal P01 (`09.00 < 10.00`) |
| `P03` | Citra | Kamera | `10.00 – 12.00` | ✅ **Diterima** | Mulai tepat saat P01 selesai (`10.00 >= 10.00`) |
| `P05` | Eka | Kamera | `11.00 – 13.00` | ❌ **Ditolak** | Bentrok dengan jadwal P03 (`11.00 < 12.00`) |
| `P04` | Dimas | Kamera | `12.00 – 14.00` | ✅ **Diterima** | Mulai tepat saat P03 selesai (`12.00 >= 12.00`) |
| `P06` | Fajar | Proyektor | `08.00 – 10.00` | ✅ **Diterima** | Barang berbeda (tidak bentrok dengan kamera) |
| `P07` | Gina | Proyektor | `10.00 – 12.00` | ✅ **Diterima** | Mulai tepat saat P06 selesai (`10.00 >= 10.00`) |

> **Hasil Akhir Simulasi:** **5 dari 7 pengajuan** berhasil dijadwalkan secara optimal tanpa satu pun konflik jadwal.

---

## 🔍 4. Trace & Analisis Kompleksitas (D06–D07)

### Penelusuran Langkah Kerja (*Trace* Kelompok Kamera)
1. **Sebelum Merge Sort (berdasarkan jam selesai):** `P01(10)`, `P02(11)`, `P03(12)`, `P04(14)`, `P05(13)`
2. **Sesudah Merge Sort (menaik):** `P01(10)` $\rightarrow$ `P02(11)` $\rightarrow$ `P03(12)` $\rightarrow$ `P05(13)` $\rightarrow$ `P04(14)`
3. **Seleksi Greedy:** `P01` masuk (`waktu_terakhir = 10`) $\rightarrow$ `P02` gugur $\rightarrow$ `P03` masuk (`waktu_terakhir = 12`) $\rightarrow$ `P05` gugur $\rightarrow$ `P04` masuk (`waktu_terakhir = 14`).

### Analisis Kompleksitas Asimtotik

| Komponen Algoritma | Kompleksitas Waktu | Kompleksitas Ruang | Penjelasan |
| :--- | :---: | :---: | :--- |
| **Merge Sort** | $O(n \log n)$ | $O(n)$ | Membagi list menjadi $\log_2 n$ tingkat rekursi dengan operasi penggabungan linear $O(n)$ di tiap tingkat. |
| **Activity Selection** | $O(n)$ | $O(n)$ | Melakukan satu kali iterasi linear terhadap daftar yang sudah terurut. |
| **Total Sistem** | **$O(n \log n)$** | **$O(n)$** | Jauh lebih efisien dibandingkan *Brute Force* yang memakan waktu eksponensial $O(2^n)$. |

**Keterbatasan Solusi:** Model saat ini mengasumsikan seluruh peminjam memiliki bobot prioritas setara (*unweighted interval scheduling*) dan belum terhubung ke basis data persisten secara *real-time*.

---

## 🧪 5. Pengujian Fungsional & Debugging (D08)

### Tabel Hasil Pengujian (`TC01 – TC07`)

| ID Uji | Skenario Pengujian | Expected Result | Actual Result | Status |
| :---: | :--- | :--- | :--- | :---: |
| **TC01** | Semua jadwal tidak bertabrakan | Semua permintaan diterima | 2 jadwal (T01, T02) diterima tanpa konflik | **PASS** |
| **TC02** | Terdapat jadwal bertabrakan (Dataset Utama) | Jadwal optimal terpilih | 5 jadwal diterima, 2 jadwal bentrok ditolak | **PASS** |
| **TC03** | Waktu mulai sama dengan waktu selesai (`10–10`) | Input ditolak | `Status: Input ditolak (Jam mulai >= jam selesai)` | **PASS** |
| **TC04** | Data peminjaman kosong (`[]`) | Pesan data kosong | `Status: Data peminjaman kosong.` | **PASS** |
| **TC05** | Waktu mulai lebih besar dari selesai (`14–12`) | Input ditolak | `Status: Input ditolak (Jam mulai >= jam selesai)` | **PASS** |
| **TC06** | Barang berbeda pada waktu sama (`09–11`) | Keduanya diterima | Kamera (T05) & Proyektor (T06) keduanya diterima | **PASS** |
| **TC07** | Waktu selesai melebihi batas 24 jam (`22–25`) | Input ditolak | `Status: Input ditolak (Jam di luar batas 0-24)` | **PASS** |

### 🛠️ Dokumentasi Perbaikan Bug (*Debugging Log*)
1. **Bug #1 — `AttributeError` saat Pengelompokan Barang:** Penggunaan struktur data *tuple* `()` pada `kelompok_barang.setdefault(barang, ())` menyebabkan error karena *tuple* bersifat *immutable* (tidak memiliki metode `.append()`). **Solusi:** Diubah menjadi *list* `[]`.
2. **Bug #2 — Validasi Interval Waktu Tidak Valid:** Sistem awalnya meloloskan jadwal dengan durasi nol (`mulai == selesai`) atau jam terbalik (`mulai > selesai`). **Solusi:** Menambahkan fungsi `validasi()` dengan syarat ketat `0 <= mulai < selesai <= 24`.

---

## 🚀 6. Cara Menjalankan Program (Reproducibility)

1. Pastikan **Python 3.x** sudah terinstal (atau buka langsung melalui **Google Colab**).
2. Unduh atau *clone* repository ini:
   ```bash
   git clone https://github.com/RaihanAli70/Proyek-Sistem-Optimasi-Penjadwalan-Peminjaman-Alat-Kampus.git
   cd Proyek-Sistem-Optimasi-Penjadwalan-Peminjaman-Alat-Kampus
   ```
3. Jalankan skrip utama untuk melihat simulasi dataset dan seluruh hasil pengujian otomatis:
   ```bash
   python activity_selection_scheduler.py
   ```
