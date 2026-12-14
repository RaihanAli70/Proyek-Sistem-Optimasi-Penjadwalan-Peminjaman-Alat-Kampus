# Implementasi algoritma Merge Sort
# ==============================================================================
# MERGE SORT
# Digunakan untuk mengurutkan peminjaman berdasarkan waktu selesai
# ==============================================================================

def merge_sort(data):
    """Mengurutkan daftar peminjaman berdasarkan waktu selesai."""
    if len(data) <= 1:
        return data.copy()

    tengah = len(data) // 2
    kiri = merge_sort(data[:tengah])
    kanan = merge_sort(data[tengah:])

    hasil = []
    i = j = 0

    while i < len(kiri) and j < len(kanan):
        if kiri[i]["selesai"] <= kanan[j]["selesai"]:
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1

    hasil.extend(kiri[i:])
    hasil.extend(kanan[j:])

    return hasil
