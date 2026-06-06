#buble sort 
myList = [8, 10, 6, 2, 4]
swapped = True 

while swapped:
    swapped = False #untuk mengdikasi bahwa tidak ada proses penukaran elemen
    for i in range(len(myList) - 1): #melakukan perulangan sepanjang banyaknya elemen dikurang 1
        if myList[i] > myList[i + 1]: #membandingkan elemen saat ini dengan elemen di depannya
            swapped = True #untuk mengindikasi bahwa akan ada proses penukaran 
            myList[i], myList[i + 1] = myList[i + 1], myList[i] # proses penukaran
           
print(myList)

#interaktif buble sort
my_list = []
swapped = True
num = int(input("Masukkan panjang elemen list yang akan diurutkan: "))

for i in range(num):
    val = float(input("Masukkan elemen list: "))
    my_list.append(val)

while swapped:
    swapped = False
    for i in range(len(my_list) - 1):
        if my_list[i] > my_list[i + 1]:
            swapped = True
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]

print("\nSorted:")
print(my_list)

#methode sorting
my_list = [8, 10, 6, 2, 4]
my_list.sort()
print(my_list)

#reverse sorting
lst = [5, 3, 1, 2, 4]
lst.reverse()
print(lst)

#the inner life of list
list_1 = [1]
list_2 = list_1
list_1[0] = 2
print(list_2)

#slice 1 awal:akhir
my_list = [10, 8, 6, 4, 2]
new_list = my_list [1:3]
print(new_list)

#slice 2 positif:negative
my_list = [10, 8, 6, 4, 2]
new_list = my_list [1:-1]
print(new_list)

#slice 3 negatif:positif
my_list = [10, 8, 6, 4, 2]
new_list = my_list [-1:1]
print(new_list)

#slice 4 akhir
my_list = [10, 8, 6, 4, 2]
new_list = my_list [:3]
print(new_list)

#slice 5 awal
my_list = [10, 8, 6, 4, 2]
new_list = my_list [3:]
print(new_list)

#slice 6 :
my_list = [10, 8, 6, 4, 2]
new_list = my_list[:]
print(new_list)

#menghapus slice
my_list = [10, 8, 6, 4, 2]
del my_list[1:3]
print(my_list)

#membuat semua elemen lis
my_list = [1, 2, 3, 4, 5]
del my_list[:]
print(my_list)

'''#menghapus list
my_list = [1, 2, 3, 4, 5]
del my_list
print(my_list)'''

#operator in
my_list = [1, 3, 12, 4, 2]
print(5 in my_list)
print(12 in my_list)

#operator not in
my_list = [1, 3, 12, 4, 2]
print(12 not in my_list)
print(5 not in my_list)

#simpel program list-1
my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]
largest = my_list[0]

for i in range(1, len(my_list)):
    if my_list[i] > largest:
        largest = my_list[i]
print(largest)

#simpel program list-2
my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]
largest = my_list[0]

for i in my_list:
    if i > largest:
        largest = i
print(largest)

#simpel program list-3
my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
to_find = 5

for i in range(len(my_list)):
    found = my_list[i] == to_find
    if found:
        break

if found:
    print("Elemen ditemukan pada index ke-", i)
else:
    print("Tidak ada di dalam list")

#kuis 21
# Angka yang saya tebak
angka_tebakan = [3, 7, 11, 42, 34, 49]

# Angka hasil undian
angka_undian = [5, 9, 11, 42, 3, 49]

# Variabel untuk menghitung kecocokan
jumlah_benar = 0
angka_yang_cocok = []

# Melakukan perulangan untuk mengecek setiap angka tebakan
for angka in angka_tebakan:
    if angka in angka_undian:
        jumlah_benar += 1
        angka_yang_cocok.append(angka)

# Menampilkan hasil
print(f"Angka tebakan Anda: {angka_tebakan}")
print(f"Angka undian: {angka_undian}")
print("-" * 42)
print(f"Anda menebak benar sebanyak: {jumlah_benar} kali")
print(f"Angka yang cocok adalah: {angka_yang_cocok}")

#kuis 22
# List awal dengan angka yang berulang
angka_asli = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]

# List baru sebagai temporary work area (wadah sementara)
angka_unik = []

# Proses perulangan untuk mengecek setiap angka
for angka in angka_asli:
    # Jika angka belum ada di dalam list angka_unik, maka masukkan
    if angka not in angka_unik:
        angka_unik.append(angka)

# Menampilkan hasil
print("List asli  :", angka_asli)
print("List unik  :", angka_unik)
