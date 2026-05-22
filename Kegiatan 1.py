nama = input("Masukkan nama mahasiswa: ")
nim = input("Masukkan nim mahasiswa: ")
prodi = input("Masukkan program studi mahasiswa: ")

print("===Data Mahasiswa===")
print("Nama =", nama)
print("NIM =", nim)
print("Program Studi =", prodi)
print(" ")

#format string yang benar
print("Selamat Datang %s," % nama)
print("Anda merupakan mahasiswa program studi %s dengan NIM %s" % (prodi, nim))
