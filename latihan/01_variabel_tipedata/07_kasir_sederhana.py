nama_barang = input('Masukkan nama barang: ')
harga_barang = int(input('Masukkan harga barang: '))
jumlah_barang = int(input('Masukkan jumlah barang: '))
uang_pembayaran = int(input('Masukkan uang pembayaran: '))

total_belanja = harga_barang * jumlah_barang
uang_kembalian = uang_pembayaran - total_belanja

print("Total belanja    :", total_belanja)
print("Uang pembayaran  :", uang_pembayaran)
print("Uang kembalian   :", uang_kembalian)