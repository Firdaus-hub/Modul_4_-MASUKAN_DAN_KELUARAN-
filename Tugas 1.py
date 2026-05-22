# Program menghitung nilai akhir mahasiswa

# Input nilai
uts = float(input("Masukkan nilai UTS : "))
uas = float(input("Masukkan nilai UAS : "))
tugas1 = float(input("Masukkan nilai Tugas 1 : "))
tugas2 = float(input("Masukkan nilai Tugas 2 : "))
quiz = float(input("Masukkan nilai Quiz : "))

# Perhitungan nilai akhir
nilai_akhir = (uts * 0.25) + (uas * 0.35) + (tugas1 * 0.20) + (tugas2 * 0.10) + (quiz * 0.10)

# Output hasil
print("Nilai akhir mahasiswa =", nilai_akhir)