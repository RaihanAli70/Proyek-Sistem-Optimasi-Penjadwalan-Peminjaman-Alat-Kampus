
import sys
from pathlib import Path

# Menambahkan folder src agar modul dapat diimpor
ROOT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT_DIR / "src"
sys.path.insert(0, str(SRC_DIR))

from merge_sort import merge_sort
from bubble_sort import bubble_sort
from fcfs import fcfs


# Dataset pengujian yang sama untuk ketiga algoritma
data = [
    {"id": "P01", "nama": "Ali", "barang": "Kamera", "mulai": 8, "selesai": 10},
    {"id": "P02", "nama": "Budi", "barang": "Kamera", "mulai": 9, "selesai": 11},
    {"id": "P03", "nama": "Citra", "barang": "Kamera", "mulai": 10, "selesai": 12},
    {"id": "P04", "nama": "Dimas", "barang": "Kamera", "mulai": 12, "selesai": 14},
]


def test_merge_sort():
    hasil = merge_sort(data)

    assert [x["id"] for x in hasil] == ["P01", "P02", "P03", "P04"]
    assert data[0]["id"] == "P01"


def test_bubble_sort():
    hasil = bubble_sort(data)

    assert [x["id"] for x in hasil] == ["P01", "P02", "P03", "P04"]
    assert data[0]["id"] == "P01"


def test_fcfs():
    diterima, ditolak = fcfs(data)

    assert [x["id"] for x in diterima] == ["P01", "P03", "P04"]
    assert [x["id"] for x in ditolak] == ["P02"]


if __name__ == "__main__":
    test_merge_sort()
    test_bubble_sort()
    test_fcfs()

    print("Semua pengujian algoritma berhasil.")
