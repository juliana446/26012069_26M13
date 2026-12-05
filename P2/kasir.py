# Kasir.py
# Tugas 1: kasir dengan diskon yang diketik pengguna dalam persen 

# Input
nama = input("Nama barang: ")
harga = int(input("Harga satuan: "))
jumlah = int(input("Jumlah beli: "))
persen = float(input("Diskon (%): "))

#Proses
total = harga * jumlah 
diskon = total * persen / 100
bayar = total - diskon 

# Output 
print(f"{nama} x{jumlah}")
print(f"Total  : Rp{total:,.Of}")
print(f"Diskon : Rp{diskon:,.Of}")
print(f"Bayar  : Rp{bayar:,.Of}")
