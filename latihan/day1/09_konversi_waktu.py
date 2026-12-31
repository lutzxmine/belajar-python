total_detik = int(input('Masukkan waktu dalam satuan detik: '))

jam = total_detik // 3600
menit = (total_detik % 3600) // 60
detik = total_detik % 60

print("Jam   :", jam)
print("Menit :", menit)
print("Detik :", detik)