# Inisialisasi list untuk menampung data
mahasiswa_list = []

# Meminta input untuk 3 mahasiswa
for i in range(1, 4):
    print(f"Masukkan data mahasiswa ke-{i}:")
    nim = input("NIM   : ")
    nama = input("Nama  : ")
    nilai = input("Nilai : ")

    # Membuat dictionary untuk setiap mahasiswa
    mhs = {
        "NIM": nim,
        "Nama": nama,
        "Nilai": nilai
    }

    # Menambahkan dictionary ke dalam list
    mahasiswa_list.append(mhs)
    print("-" * 20)

# Menampilkan seluruh data mahasiswa
print("\n===== DATA MAHASISWA =====")
for i, mhs in enumerate(mahasiswa_list, start=1):
    print(f"Mahasiswa {i}")
    print(f"NIM   : {mhs['NIM']}")
    print(f"Nama  : {mhs['Nama']}")
    print(f"Nilai : {mhs['Nilai']}")
