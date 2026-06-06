#List comprehension
pangkat = [x ** 2 for x in range(10)]
print(pangkat)
dua_pangkat = [2 ** x for x in range(8)]
print(dua_pangkat)
ganjil = [x for x in pangkat if x % 2 != 0]
print(ganjil)
genap = [x for x in pangkat if x % 2 == 0]
print(genap)

#array 2D
KOSONG = " "
BENTENG = "B"
KUDA = "K"
papan_catur = [[KOSONG for i in range(8)] for j in range(8)]

papan_catur[0][0] = BENTENG
papan_catur[0][7] = BENTENG
papan_catur[7][0] = BENTENG
papan_catur[7][7] = BENTENG

papan_catur[4][2] = KUDA
for baris in papan_catur:
    print(" ".join(baris))

#list multidimensi
kamar = [[[False for k in range(20)] for l in range(15)] for g in range(3)]
#pengantin baru menyewa kamar di gedung 2 lantai 10 nomor 14
kamar[1][9][13] = True
#tamu masuk ke kamar no 20 di lantai 15 gedung 3
kamar[2][14][19] = True
#tamu keluar dari kamar no 2 di lantai 5 gedung 1
kamar[0][4][1] = False

tersedia = 0
for no_kamar in range(20):
    if not kamar[2][14][no_kamar]:
        tersedia += 1
print("Jumlah kamar tersedia: ", tersedia)

#function
def alamat(jalan,kota,provinsi,kodepos):
    print(f"Alamat anda di ", "Jl. ", jalan, "Kota/Kab. ", kota, "Provinsi: ", provinsi, "Kodepos: ", kodepos)
    
jln = input("Masukkan nama jalan: ")
kt = input("Masukkan nama kota/kabupaten: ")
prv = input("Masukkan nama provinsi: ")
kps = input("Masukkan kode pos: ")

alamat(jln,kt,prv,kps)

#kuis 1
# List comprehension: (nilai * 3) dilakukan jika nilai habis dibagi 2
hasil = [i * 3 for i in range(1, 11) if i % 2 == 0]

print(hasil)

#kuis 2
# Membuat 1-9 secara otomatis
# Baris 0: [1, 2, 3], Baris 1: [4, 5, 6], dst.
array_2d = [[(i * 3 + j + 1) for j in range(3)] for i in range(3)]

# Menampilkan hasil
for baris in array_2d:
    print(baris)

#kuis 3
data = [[2, 4], [6, 8], [10, 12]]

# Menggunakan nested list comprehension untuk meratakan list
flatten_list = [elemen for baris in data for elemen in baris]

print(flatten_list)

#kuis 4
# 1. Definisi fungsi dengan parameter
def hitung_luas_persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    return luas

# 2. Memanggil fungsi dengan nilai yang ditentukan
p = 8
l = 5
hasil = hitung_luas_persegi_panjang(p, l)

# 3. Menampilkan hasil
print(f"Panjang: {p}")
print(f"Lebar: {l}")
print(f"Luas Persegi Panjang: {hasil}")