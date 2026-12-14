
import sys
import csv
import time
from pathlib import Path
from collections import defaultdict

# Menentukan folder utama proyek
ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

from datasets.generator import generate_dataset
from src.merge_sort import merge_sort
from src.bubble_sort import bubble_sort
from src.fcfs import fcfs


# Skala dataset dan jumlah pengulangan
UKURAN_DATASET = [10, 50, 100, 250, 500, 750, 1000]
JUMLAH_PENGULANGAN = 30
SEED_AWAL = 42


def kelompokkan_data(data):
    """Memisahkan peminjaman berdasarkan kategori barang."""

    kelompok = defaultdict(list)

    for aktivitas in data:
        kelompok[aktivitas["barang"]].append(aktivitas)

    return kelompok


def greedy_selection(data_urut):
    """Menjalankan Greedy Activity Selection."""

    diterima = []
    ditolak = []
    waktu_akhir = -1

    for aktivitas in data_urut:
        if aktivitas["mulai"] >= waktu_akhir:
            diterima.append(aktivitas)
            waktu_akhir = aktivitas["selesai"]
        else:
            ditolak.append(aktivitas)

    return diterima, ditolak


def jalankan_greedy(data, algoritma_sort):
    """
    Menggabungkan algoritma pengurutan dengan
    Greedy Activity Selection untuk setiap kategori.
    """

    total_diterima = 0
    total_ditolak = 0

    kelompok = kelompokkan_data(data)

    for daftar in kelompok.values():
        data_urut = algoritma_sort(daftar)

        diterima, ditolak = greedy_selection(data_urut)

        total_diterima += len(diterima)
        total_ditolak += len(ditolak)

    return total_diterima, total_ditolak


def jalankan_fcfs(data):
    """Menjalankan FCFS untuk setiap kategori barang."""

    total_diterima = 0
    total_ditolak = 0

    kelompok = kelompokkan_data(data)

    for daftar in kelompok.values():
        diterima, ditolak = fcfs(daftar)

        total_diterima += len(diterima)
        total_ditolak += len(ditolak)

    return total_diterima, total_ditolak


def ukur_performa(fungsi, data):
    """Mengukur waktu eksekusi suatu algoritma."""

    mulai = time.perf_counter()

    diterima, ditolak = fungsi(data)

    selesai = time.perf_counter()

    waktu_eksekusi = selesai - mulai

    return waktu_eksekusi, diterima, ditolak


def jalankan_benchmark():

    hasil_eksperimen = []

    print("=" * 65)
    print("BENCHMARK ALGORITMA PENJADWALAN PEMINJAMAN")
    print("=" * 65)

    for ukuran in UKURAN_DATASET:

        print(f"\nMenguji dataset dengan {ukuran} data...")

        for pengulangan in range(JUMLAH_PENGULANGAN):

            seed = SEED_AWAL + pengulangan

            # Dataset yang sama digunakan oleh ketiga metode
            dataset = generate_dataset(ukuran, seed=seed)

            # Merge Sort + Greedy
            waktu_merge, diterima_merge, ditolak_merge = (
                ukur_performa(
                    lambda d: jalankan_greedy(d, merge_sort),
                    dataset
                )
            )

            # Bubble Sort + Greedy
            waktu_bubble, diterima_bubble, ditolak_bubble = (
                ukur_performa(
                    lambda d: jalankan_greedy(d, bubble_sort),
                    dataset
                )
            )

            # FCFS
            waktu_fcfs, diterima_fcfs, ditolak_fcfs = (
                ukur_performa(jalankan_fcfs, dataset)
            )

            hasil_eksperimen.append({
                "ukuran_dataset": ukuran,
                "pengulangan": pengulangan + 1,
                "seed": seed,

                "waktu_merge_sort": waktu_merge,
                "diterima_merge_sort": diterima_merge,
                "ditolak_merge_sort": ditolak_merge,

                "waktu_bubble_sort": waktu_bubble,
                "diterima_bubble_sort": diterima_bubble,
                "ditolak_bubble_sort": ditolak_bubble,

                "waktu_fcfs": waktu_fcfs,
                "diterima_fcfs": diterima_fcfs,
                "ditolak_fcfs": ditolak_fcfs
            })

    # Membuat folder hasil jika belum tersedia
    folder_hasil = ROOT_DIR / "results"
    folder_hasil.mkdir(exist_ok=True)

    file_csv = folder_hasil / "benchmark_results.csv"

    # Menyimpan seluruh hasil eksperimen ke CSV
    with open(file_csv, "w", newline="", encoding="utf-8") as file:

        kolom = hasil_eksperimen[0].keys()

        penulis = csv.DictWriter(file, fieldnames=kolom)

        penulis.writeheader()
        penulis.writerows(hasil_eksperimen)

    # Menampilkan ringkasan
    print("\n" + "=" * 65)
    print("BENCHMARK SELESAI")
    print("=" * 65)

    print("Jumlah ukuran dataset :", len(UKURAN_DATASET))
    print("Pengulangan per ukuran:", JUMLAH_PENGULANGAN)
    print("Total eksperimen      :", len(hasil_eksperimen))
    print("Lokasi hasil CSV      :", file_csv)

    print("\nRata-rata waktu eksekusi:")

    for ukuran in UKURAN_DATASET:

        data_ukuran = [
            baris for baris in hasil_eksperimen
            if baris["ukuran_dataset"] == ukuran
        ]

        rata_merge = sum(
            baris["waktu_merge_sort"] for baris in data_ukuran
        ) / JUMLAH_PENGULANGAN

        rata_bubble = sum(
            baris["waktu_bubble_sort"] for baris in data_ukuran
        ) / JUMLAH_PENGULANGAN

        rata_fcfs = sum(
            baris["waktu_fcfs"] for baris in data_ukuran
        ) / JUMLAH_PENGULANGAN

        print(f"\nDataset {ukuran} data:")
        print(f"  Merge Sort : {rata_merge:.8f} detik")
        print(f"  Bubble Sort: {rata_bubble:.8f} detik")
        print(f"  FCFS       : {rata_fcfs:.8f} detik")


if __name__ == "__main__":
    jalankan_benchmark()
