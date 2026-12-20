
import csv
from pathlib import Path
from collections import defaultdict

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
CSV_FILE = ROOT / "results" / "benchmark_results.csv"
OUTPUT_DIR = ROOT / "figures"

OUTPUT_DIR.mkdir(exist_ok=True)

data = defaultdict(list)

with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        ukuran = int(row["ukuran_dataset"])
        data[ukuran].append(row)

ukuran_dataset = sorted(data.keys())

metode = {
    "Merge Sort + Greedy": "waktu_merge_sort",
    "Bubble Sort + Greedy": "waktu_bubble_sort",
    "FCFS": "waktu_fcfs"
}

# Grafik 1: Perbandingan waktu eksekusi (Linear)
plt.figure(figsize=(10, 6))

for nama, kolom in metode.items():
    rata_rata = [
        sum(float(row[kolom]) for row in data[ukuran]) / len(data[ukuran])
        for ukuran in ukuran_dataset
    ]
    plt.plot(ukuran_dataset, rata_rata, marker="o", label=nama)

plt.title("Perbandingan Waktu Eksekusi Algoritma")
plt.xlabel("Jumlah Data")
plt.ylabel("Waktu Eksekusi (detik)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "perbandingan_waktu.png", dpi=300)
plt.close()


# Grafik 2: Perbandingan waktu eksekusi (Log-Log)
plt.figure(figsize=(10, 6))

for nama, kolom in metode.items():
    rata_rata = [
        sum(float(row[kolom]) for row in data[ukuran]) / len(data[ukuran])
        for ukuran in ukuran_dataset
    ]

    plt.loglog(
        ukuran_dataset,
        rata_rata,
        marker="o",
        label=nama
    )

plt.title("Perbandingan Waktu Eksekusi Algoritma (Log-Log)")
plt.xlabel("Jumlah Data (Skala Log)")
plt.ylabel("Waktu Eksekusi (detik, Skala Log)")
plt.legend()
plt.grid(True, which="both")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "perbandingan_waktu_log.png", dpi=300)
plt.close()


# Grafik 3: Rata-rata jumlah peminjaman diterima
plt.figure(figsize=(10, 6))

kolom_diterima = {
    "Merge Sort + Greedy": "diterima_merge_sort",
    "Bubble Sort + Greedy": "diterima_bubble_sort",
    "FCFS": "diterima_fcfs"
}

for nama, kolom in kolom_diterima.items():
    rata_rata = [
        sum(int(row[kolom]) for row in data[ukuran]) / len(data[ukuran])
        for ukuran in ukuran_dataset
    ]
    plt.plot(ukuran_dataset, rata_rata, marker="o", label=nama)

plt.title("Rata-rata Jumlah Peminjaman Diterima")
plt.xlabel("Jumlah Data")
plt.ylabel("Jumlah Peminjaman Diterima")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "perbandingan_peminjaman.png", dpi=300)
plt.close()


# Grafik 4: Persentase peminjaman diterima
plt.figure(figsize=(10, 6))

for nama, kolom in kolom_diterima.items():
    persentase = [
        (
            sum(int(row[kolom]) for row in data[ukuran])
            / (len(data[ukuran]) * ukuran)
        ) * 100
        for ukuran in ukuran_dataset
    ]
    plt.plot(ukuran_dataset, persentase, marker="o", label=nama)

plt.title("Persentase Peminjaman yang Diterima")
plt.xlabel("Jumlah Data")
plt.ylabel("Persentase Diterima (%)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "persentase_peminjaman.png", dpi=300)
plt.close()


print("Semua grafik berhasil dibuat!")
print("Lokasi penyimpanan:", OUTPUT_DIR)
