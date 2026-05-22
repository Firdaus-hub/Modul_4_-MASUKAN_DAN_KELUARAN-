# Program input dan menampilkan data pasien

# List untuk menyimpan data pasien
data_pasien = []

# Input data 5 pasien
for i in range(5):
    print(f"\nInput Data Pasien ke-{i+1}")
    
    nama = input("Nama Pasien : ")
    jenis_kelamin = input ("Jenis Kelamin :")
    umur = input("Umur : ")
    alamat = input("Alamat : ")
    penyakit = input("Penyakit : ")
    nomor_hp = input("Nomor HP : ")
    
    # Menyimpan data ke dalam list
    pasien = [nama, umur, alamat, penyakit, nomor_hp]
    data_pasien.append(pasien)

# Menampilkan data pasien
print("\n=== DATA PASIEN ===")
for i, pasien in enumerate(data_pasien, start=1):
    print(f"\nPasien ke-{i}")
    print("Nama       :", pasien[0])
    print("Umur       :", pasien[1])
    print("Alamat     :", pasien[2])
    print("Penyakit   :", pasien[3])
    print("Nomor HP   :", pasien[4])
    