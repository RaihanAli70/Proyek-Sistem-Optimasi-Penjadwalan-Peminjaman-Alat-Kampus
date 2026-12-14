
import random


def generate_dataset(jumlah, seed=42):
    """
    Membuat dataset peminjaman secara otomatis.

    Setiap data memiliki:
    id, nama, barang, mulai, dan selesai.
    """

    rng = random.Random(seed)

    daftar_nama = [
        "Ali", "Budi", "Citra", "Dimas", "Eka",
        "Fajar", "Gina", "Hana", "Indra", "Joko"
    ]

    daftar_barang = [
        "Kamera", "Proyektor", "Mikrofon",
        "Laptop", "Tripod"
    ]

    dataset = []

    for i in range(jumlah):
        mulai = rng.randint(0, 22)
        durasi = rng.randint(1, min(4, 24 - mulai))
        selesai = mulai + durasi

        aktivitas = {
            "id": f"P{i + 1:04d}",
            "nama": rng.choice(daftar_nama),
            "barang": rng.choice(daftar_barang),
            "mulai": mulai,
            "selesai": selesai
        }

        dataset.append(aktivitas)

    return dataset


if __name__ == "__main__":
    data = generate_dataset(10, seed=42)

    print("Contoh Dataset Peminjaman")
    print("=" * 50)

    for aktivitas in data:
        print(aktivitas)

    print("=" * 50)
    print("Jumlah data:", len(data))
