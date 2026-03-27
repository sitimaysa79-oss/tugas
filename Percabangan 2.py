# 1. Mengambil input dari pengguna 
tiket1 = int(input("Isikan Umur Tiket 1: "))
tiket2 = int(input("Isikan Umur Tiket 2: "))
tiket3 = int(input("Isikan Umur Tiket 3: "))

# 2. Masukkan ke dalam list agar bisa diproses satu per satu
daftar_tiket = [tiket1, tiket2, tiket3]
total_harga_bayar = 0

print("\n--- Hasil Perhitungan Harga Tiket ---")

# 3. Lakukan pengecekan kondisi untuk setiap tiket
for i, usia in enumerate(daftar_tiket, 1):
    # Logika penentuan harga berdasarkan aturan taman hiburan 
    if 0 <= usia <= 12:
        harga = 10000 # Anak-anak 
    elif 13 <= usia <= 17:
        harga = 15000 # Remaja 
    elif 18 <= usia <= 59:
        harga = 25000 # Dewasa 
    elif usia >= 60:
        harga = 0     # Lansia: Gratis 
    else:
        harga = 0
        print(f"Peringatan: Usia tiket {i} tidak valid!")

    # Tambahkan ke total 
    total_harga_bayar += harga
    print(f"Harga Tiket {i} (Usia {usia} tahun): Rp {harga}")

# 4. Tampilkan total harga yang harus dibayar 
print("-" * 35)
print(f"TOTAL YANG HARUS DIBAYAR: Rp {total_harga_bayar}")