# ==============================================================================
# FIRST COME FIRST SERVED (FCFS)
# Penjadwalan berdasarkan urutan kedatangan peminjaman
# ==============================================================================

def fcfs(data):
    """
    Memproses peminjaman berdasarkan urutan kedatangan.

    Setiap peminjaman diperiksa terhadap seluruh jadwal
    yang telah diterima sebelumnya.
    """

    diterima = []
    ditolak = []

    for aktivitas in data:

        bertabrakan = False

        for jadwal in diterima:

            if (
                aktivitas["mulai"] < jadwal["selesai"]
                and aktivitas["selesai"] > jadwal["mulai"]
            ):
                bertabrakan = True
                break

        if bertabrakan:
            ditolak.append(aktivitas)
        else:
            diterima.append(aktivitas)

    return diterima, ditolak
