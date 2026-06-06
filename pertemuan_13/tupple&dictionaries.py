#membuat tuple
angka = (1, 2, 3, 4, 5)
print(angka)
print(angka[0])


#membuat tuple
buah = ("mangga", "pisang", "jeruk")
#menampilkan seluruh isi tuple
print("Isi tuple: ", buah)
#mengakses elemen tuple
print("Buah pertama: ", buah[0])
print("Buah kedua: ", buah[1])

#looping tuple
for item in buah:
    print("Buah: ", item)


#memodifikasi tuple
#tuple awal 
data_tuple = (1, 2, 3)
#ubah ke list dulu
temp = list(data_tuple)
#memodifikasi data
temp[0] = 10
#balik lagi ke tuple
data_tuple = tuple(temp)
print("Tuple setelah dimodifikasi: ", data_tuple)

#menggunakan tuple dengan len(), +, *  in dan not in
data_tuple = (1, 2, 3, 4)

#len() menghitung jumlah elemen
print("Jumlah elemen: ", len(data_tuple) )

# (+) menggabungkan tuple
tuple2 = (5,6)
hasil_gabung = data_tuple + tuple2
print("Hasil penggabungan: ", hasil_gabung)

#(*) mengulang tuple
hasil_kali = data_tuple * 2
print("Hasil perkalian: ", hasil_kali)

#in untuk mengecek apakah ada elemen
print("Apakah 3 ada di tuple?", 3 in data_tuple)

#not in untuk mengecek apakah tidak ada elemen
print("Apakah 8 tidak ada di tuple?", 8 not in data_tuple)


#penugasan simultan pada tuple
data = (10, 20, 30)
#penugasan simultan
A, B, C = data

print(A)
print(B)
print(C)


#membuat dictionary dan tampilkan
data = {
    "nama": "Abdus ",
    "umur": 19,
    "alamat": "Cirebon"

}
#menampilkan dictionary
print(data)
#menampilkan isi tertentu
print("Nama: ", data["nama"] )
print("Alamat: ", data["alamat"])


#mengakses dictionary
data = {
    "nama": "Abdus",
    "umur": 19,
    "alamat": "Cirebon"
}

#akses dengan key
print(data["nama"])
print(data["umur"])

#akses pakai get()
print(data.get("alamat"))
print(data.get("hobi"))


#methode keys()
data = {
    "nama": "abdus",
    "pekerjaan": "Mahasiswa",
    "prodi": "Informatika"

}

#ambil semua kry
kunci = data.keys()

print(kunci)

#looping key
for key in data.keys():
    print(key)


#methode value()
data = {
    "nama": "abdus",
    "umur": "19",
    "pekerjaan": "Mahasiswa"
}

hasil = data.values()
print(hasil)

#methode item()
data = {
    "buah": "apel",
    "angka": 13,
    "huruf": "B"
}

hasil = data.items()
print(hasil)

#methode update
data = {"nama" : "abdus",
         "umur" : 19
        }
data.update({"umur": 20,"hobi": "futsal"})
print(data)

#methode popitem()
data = {
         "buah" : "mangga",
         "angka" : 13,
         "huruf" : "B"
}

hasil = data.popitem()
print(hasil)
print(data)

#soal 13
#memodifikasi dictionary
#memiliki key
data = {"nama": "abdus", "umur": 17}
data["umur"]=18
#key belum ada
data["skill"]= "programming"

data.update({"umur": 19,
             "hobi": "futsal"
            })
data.pop("umur")

data.popitem()

data.clear()

print(data)

#soal 14
#menggunakan exception 
nilai_mahasiswa = {
    "Anto": 80,
    "Budi": 90,
    "Dewi": 95
}

#input nama yang akan dicari
cari_nama = input("Masukkan nama yang akan dicari: ")

try:
    skor = nilai_mahasiswa[cari_nama]
    print(f"Nama: ", cari_nama)
    print("Skor: ", skor)

except KeyError:
    print("Data tidak ditemukan!")

print("Program selesai!")

#soal 15 menangani multi excception
#membuat dictionary
daftar_kontak = {
    "Candra": "1234",
    "Dion": "4321"
}

#simulasi input
key_cari = "Anto"

try:
    hasil = daftar_kontak[key_cari]
    print(f"Kontak ditemukan: {hasil}")
except (KeyError, TypeError) as error_sistem:
    print(f"Terjadi error saat pencarian: {error_sistem}")
