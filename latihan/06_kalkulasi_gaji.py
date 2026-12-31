nama_karyawan = input('Masukkan nama karyawan: ')
gaji_pokok = int(input('Masukkan gaji pokok karyawan: '))
bonus = int(input('Masukkan bonus karyawan: '))
potongan = int(input('Masukkan potongan karyawan: '))

gaji_bersih = gaji_pokok + bonus - potongan
print("Nama         :", nama_karyawan)
print("Gaji bersih  :", gaji_bersih)