

# APLIKASI PERPUSTAKAAN MINI

denda = 2000
maksimal_hari = 7

buku = [
    "Laskar Pelangi",
    "Bumi Manusia",
    "Filosofi Teras",
    "Negeri 5 Menara",
    "Pulang",
    "Atomic Habits",
    "Clean Code",
    "Laut Bercerita",
    "Cantik Itu Luka",
    "Bumi"
]

status = [
    "Tersedia", "Tersedia", "Dipinjam",
    "Tersedia", "Tersedia", "Tersedia",
    "Dipinjam", "Tersedia", "Tersedia",
    "Tersedia"
]

nama_peminjam = [
    None, None, "Andi", None, None,
    None, "Budi", None, None, None
]


# INCLUDE 1: VALIDASI DATA
def validasi_data(data):
    if data.strip() == "":
        print("Data tidak boleh kosong.")
        return False
    return True


# INCLUDE 2: CEK KETERSEDIAAN BUKU
def cek_ketersediaan(nomor):
    if 1 <= nomor <= len(buku):
        if status[nomor - 1] == "Tersedia":
            return True
        else:
            print("Buku sedang dipinjam.")
            return False
    else:
        print("Nomor buku tidak ditemukan.")
        return False


# 1. TAMBAH DATA BUKU
def tambah_buku():
    print("\n=== TAMBAH DATA BUKU ===")

    judul = input("Masukkan judul buku: ")

    if not validasi_data(judul):
        return

    buku.append(judul)
    status.append("Tersedia")
    nama_peminjam.append(None)

    print("Buku berhasil ditambahkan.")


# 2. TAMPILKAN DATA BUKU
def daftar_buku():
    print("\n=== DAFTAR BUKU ===")

    for i in range(len(buku)):
        print(f"{i + 1}. {buku[i]} - {status[i]}")


# 3. UBAH DATA BUKU
def ubah_buku():
    daftar_buku()

    try:
        nomor = int(input("\nMasukkan nomor buku: "))

        if 1 <= nomor <= len(buku):
            if status[nomor - 1] == "Dipinjam":
                print("Buku sedang dipinjam, tidak bisa diubah.")
                return

            judul = input("Masukkan judul baru: ")

            if validasi_data(judul):
                buku[nomor - 1] = judul
                print("Data buku berhasil diubah.")
        else:
            print("Nomor buku tidak ditemukan.")

    except ValueError:
        print("Masukkan nomor berupa angka.")


# 4. HAPUS DATA BUKU
def hapus_buku():
    daftar_buku()

    try:
        nomor = int(input("\nMasukkan nomor buku: "))

        if 1 <= nomor <= len(buku):
            if status[nomor - 1] == "Dipinjam":
                print("Buku sedang dipinjam, tidak bisa dihapus.")
                return

            buku.pop(nomor - 1)
            status.pop(nomor - 1)
            nama_peminjam.pop(nomor - 1)

            print("Data buku berhasil dihapus.")
        else:
            print("Nomor buku tidak ditemukan.")

    except ValueError:
        print("Masukkan nomor berupa angka.")


# 5. CARI BUKU
def cari_buku():
    print("\n=== CARI BUKU ===")

    kata = input("Masukkan judul buku: ")

    if not validasi_data(kata):
        return

    ditemukan = False

    for i in range(len(buku)):
        if kata.lower() in buku[i].lower():
            print(f"{i + 1}. {buku[i]} - {status[i]}")
            ditemukan = True

    if not ditemukan:
        print("Buku tidak ditemukan.")


# 6. PROSES PEMINJAMAN BUKU
def pinjam_buku():
    daftar_buku()

    try:
        nomor = int(input("\nPilih nomor buku: "))

        if cek_ketersediaan(nomor):

            nama = input("Nama peminjam: ")

            if not validasi_data(nama):
                return

            nama_peminjam[nomor - 1] = nama
            status[nomor - 1] = "Dipinjam"

            print("Buku berhasil dipinjam.")

    except ValueError:
        print("Masukkan nomor berupa angka.")


# 7. PROSES PENGEMBALIAN BUKU
def kembali_buku():
    try:
        nomor = int(input("\nMasukkan nomor buku: "))

        if 1 <= nomor <= len(buku):

            if status[nomor - 1] == "Dipinjam":

                print("Nama peminjam:", nama_peminjam[nomor - 1])

                hari = int(input("Lama peminjaman (hari): "))

                if hari < 0:
                    print("Jumlah hari tidak valid.")
                    return

                total_denda = 0

                if hari > maksimal_hari:
                    total_denda = (hari - maksimal_hari) * denda

                status[nomor - 1] = "Tersedia"
                nama_peminjam[nomor - 1] = None

                print("Buku berhasil dikembalikan.")
                print("Total denda: Rp", total_denda)

            else:
                print("Buku belum dipinjam.")

        else:
            print("Nomor buku tidak ditemukan.")

    except ValueError:
        print("Masukkan angka dengan benar.")


# 8. TAMPILKAN DATA PEMINJAMAN
def tampilkan_peminjaman():
    print("\n=== DATA PEMINJAMAN ===")

    ditemukan = False

    for i in range(len(buku)):
        if status[i] == "Dipinjam":
            print("----------------------")
            print("Nomor Buku :", i + 1)
            print("Judul Buku :", buku[i])
            print("Peminjam   :", nama_peminjam[i])
            print("Status     :", status[i])
            ditemukan = True

    if not ditemukan:
        print("Belum ada data peminjaman.")


# 9. MENAMPILKAN RINGKASAN
def ringkasan():
    tersedia = status.count("Tersedia")
    dipinjam = status.count("Dipinjam")

    print("\n=== RINGKASAN PERPUSTAKAAN ===")
    print("Jumlah seluruh buku :", len(buku))
    print("Buku tersedia       :", tersedia)
    print("Buku dipinjam       :", dipinjam)


# MENU UTAMA
def menu():
    while True:
        print("\n================================")
        print("     APLIKASI PERPUSTAKAAN MINI")
        print("================================")
        print("1. Tambah Data Buku")
        print("2. Tampilkan Data Buku")
        print("3. Ubah Data Buku")
        print("4. Hapus Data Buku")
        print("5. Cari Buku")
        print("6. Pinjam Buku")
        print("7. Kembalikan Buku")
        print("8. Tampilkan Data Peminjaman")
        print("9. Tampilkan Ringkasan")
        print("10. Keluar")
        print("================================")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_buku()
        elif pilihan == "2":
            daftar_buku()
        elif pilihan == "3":
            ubah_buku()
        elif pilihan == "4":
            hapus_buku()
        elif pilihan == "5":
            cari_buku()
        elif pilihan == "6":
            pinjam_buku()
        elif pilihan == "7":
            kembali_buku()
        elif pilihan == "8":
            tampilkan_peminjaman()
        elif pilihan == "9":
            ringkasan()
        elif pilihan == "10":
            print("Terima kasih sudah menggunakan perpustakaan.")
            break
        else:
            print("Pilihan tidak valid.")


# MENJALANKAN PROGRAM
menu()
