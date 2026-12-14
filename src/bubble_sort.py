# ==============================================================================
# BUBBLE SORT
# Mengurutkan peminjaman berdasarkan waktu selesai
# ==============================================================================

def bubble_sort(data):
    """Mengurutkan daftar peminjaman menggunakan Bubble Sort."""

    hasil = data.copy()
    n = len(hasil)

    for i in range(n):
        for j in range(0, n - i - 1):

            if hasil[j]["selesai"] > hasil[j + 1]["selesai"]:
                hasil[j], hasil[j + 1] = (
                    hasil[j + 1],
                    hasil[j]
                )

    return hasil
