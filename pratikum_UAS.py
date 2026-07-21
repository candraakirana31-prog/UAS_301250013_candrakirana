import os

FILE_DATA = "data_gaji.txt"
data_karyawan = []

def hitung_gaji_pokok(golongan):
    """Menentukan gaji pokok berdasarkan golongan (dict lookup)."""
    tabel_gaji_pokok = {
        "A": 200000,
        "B": 350000
    }
    return tabel_gaji_pokok.get(golongan.upper(), 0)

def hitung_tunjangan(golongan, status):
    """Menentukan tunjangan berdasarkan golongan dan status (dict lookup)."""
    tabel_tunjangan = {
        "A": {"NIKAH": 50000, "BELUM": 25000},
        "B": {"NIKAH": 75000, "BELUM": 60000}
    }
    golongan = golongan.upper()
    status = status.upper()
    if golongan in tabel_tunjangan and status in tabel_tunjangan[golongan]:
        return tabel_tunjangan[golongan][status]
    return 0


def hitung_potongan_iuran(gaji_pokok, tunjangan):
    """
    Potongan iuran = (gaji pokok + tunjangan) * prosentase
    Prosentase:
        gaji pokok <= 300000  -> 5%
        gaji pokok >  300000  -> 10%
    """
    if gaji_pokok <= 300000:
        prosentase = 0.05
    else:
        prosentase = 0.10
    return (gaji_pokok + tunjangan) * prosentase


def hitung_gaji_bersih(gaji_pokok, tunjangan, potongan_iuran):
    """Gaji bersih = gaji pokok + tunjangan - potongan iuran."""
    return gaji_pokok + tunjangan - potongan_iuran

def simpan_ke_file():
    """Menyimpan seluruh isi list data_karyawan ke file text."""
    with open(FILE_DATA, "w") as f:
        for karyawan in data_karyawan:
            baris = (
                f"{karyawan['nama']}|{karyawan['golongan']}|{karyawan['status']}|"
                f"{karyawan['gaji_pokok']}|{karyawan['tunjangan']}|"
                f"{karyawan['potongan_iuran']}|{karyawan['gaji_bersih']}\n"
            )
            f.write(baris)

def muat_dari_file():
    """Memuat data dari file text ke list data_karyawan (dipanggil saat program start)."""
    data_karyawan.clear()
    if not os.path.exists(FILE_DATA):
        return
    with open(FILE_DATA, "r") as f:
        for baris in f:
            baris = baris.strip()
            if not baris:
                continue
            bagian = baris.split("|")
            if len(bagian) != 7:
                continue
            karyawan = {
                "nama": bagian[0],
                "golongan": bagian[1],
                "status": bagian[2],
                "gaji_pokok": float(bagian[3]),
                "tunjangan": float(bagian[4]),
                "potongan_iuran": float(bagian[5]),
                "gaji_bersih": float(bagian[6]),
            }
            data_karyawan.append(karyawan)


def input_data():
    print("\n=== INPUT DATA KARYAWAN ===")
    nama = input("Nama Karyawan       : ").strip()

    golongan = input("Golongan (A/B)       : ").strip().upper()
    while golongan not in ("A", "B"):
        print("Golongan tidak valid! Masukkan A atau B.")
        golongan = input("Golongan (A/B)       : ").strip().upper()

    status = input("Status (Nikah/Belum) : ").strip().upper()
    while status not in ("NIKAH", "BELUM"):
        print("Status tidak valid! Masukkan Nikah atau Belum.")
        status = input("Status (Nikah/Belum) : ").strip().upper()

    gaji_pokok = hitung_gaji_pokok(golongan)
    tunjangan = hitung_tunjangan(golongan, status)
    potongan_iuran = hitung_potongan_iuran(gaji_pokok, tunjangan)
    gaji_bersih = hitung_gaji_bersih(gaji_pokok, tunjangan, potongan_iuran)

    karyawan = {
        "nama": nama,
        "golongan": golongan,
        "status": status.capitalize(),
        "gaji_pokok": gaji_pokok,
        "tunjangan": tunjangan,
        "potongan_iuran": potongan_iuran,
        "gaji_bersih": gaji_bersih,
    }

    data_karyawan.append(karyawan)
    simpan_ke_file()

    print("\n--- Hasil Hitung Gaji ---")
    tampilkan_satu(karyawan)
    print("Data berhasil disimpan!\n")


def tampilkan_satu(karyawan):
    print(f"Nama Karyawan  : {karyawan['nama']}")
    print(f"Golongan       : {karyawan['golongan']}")
    print(f"Status         : {karyawan['status']}")
    print(f"Gaji Pokok     : Rp. {karyawan['gaji_pokok']:,.0f}")
    print(f"Tunjangan      : Rp. {karyawan['tunjangan']:,.0f}")
    print(f"Potongan Iuran : Rp. {karyawan['potongan_iuran']:,.0f}")
    print(f"Gaji Bersih    : Rp. {karyawan['gaji_bersih']:,.0f}")


def tampilkan_data():
    print("\n=== DAFTAR DATA GAJI KARYAWAN ===")
    if not data_karyawan:
        print("Belum ada data.\n")
        return

    for i, karyawan in enumerate(data_karyawan, start=1):
        print(f"\nData ke-{i}")
        print("-" * 30)
        tampilkan_satu(karyawan)
    print()


def hapus_data():
    print("\n=== HAPUS DATA KARYAWAN ===")
    if not data_karyawan:
        print("Belum ada data untuk dihapus.\n")
        return

    for i, karyawan in enumerate(data_karyawan, start=1):
        print(f"{i}. {karyawan['nama']} (Golongan {karyawan['golongan']})")

    try:
        pilihan = int(input("Pilih nomor data yang ingin dihapus (0=batal): "))
    except ValueError:
        print("Input tidak valid.\n")
        return

    if pilihan == 0:
        print("Dibatalkan.\n")
        return

    if 1 <= pilihan <= len(data_karyawan):
        terhapus = data_karyawan.pop(pilihan - 1)
        simpan_ke_file()
        print(f"Data '{terhapus['nama']}' berhasil dihapus.\n")
    else:
        print("Nomor tidak ditemukan.\n")


def tampilkan_menu():
    print("=" * 40)
    print(" APLIKASI PENGHITUNG GAJI KARYAWAN")
    print("=" * 40)
    print("1. Input Data & Hitung Gaji")
    print("2. Tampilkan Data")
    print("3. Hapus Data")
    print("4. Keluar")
    print("=" * 40)


def main():
    muat_dari_file()
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            input_data()
        elif pilihan == "2":
            tampilkan_data()
        elif pilihan == "3":
            hapus_data()
        elif pilihan == "4":
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.\n")


if __name__ == "__main__":
    main()