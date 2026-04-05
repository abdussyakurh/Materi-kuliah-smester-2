'''
#index list
angka = [10, 2, 3, 68, 90] #membuat list
print("Isi list dari awal :", angka) #print list di awal

angka[0] = 60 #mengubah elemen pertama pada list
print("Isi list sebelumnya :", angka) #print list setelah diubah

angka[3] = angka[4] #mengubah elemen keempat pada list
print("Isi list setelahnya :", angka) #print list setelah diubah

#mengakses list
angka = [30, 20, 10, 50, 40]
print(angka[3])#mengakses elemen ke empat pada list

angka = [30, 20, 10, 50, 40]
print(angka)#mengakses semua elemen pada list

#fungsi len
nomor = [55, 23, 67, 89, 12, 34, 56, 78, 90, 100]
print("\n panjang list : ", len(nomor))#menampilkan jumlah elemen pada list

#menghapus elemen pada list
number = [32, 1, 27, 3, 14]
del number[2]
print(len(number))
print(number)


print(number[4])
number[4] = 100

#negative index
angka = [10, 3, 68, 90]
print(angka[-4])

#kuis 19
topi_list = [1, 2, 3, 4, 5]

input_angka = int(input("Masukkan suatu angka: ")) #langkah 1 : meminta user memasukkan suatu angka
topi_list[2] = input_angka # mengubah elemen ketiga pada list

topi_list.pop() #langkah 2 : menghapus elemen terakhir pada list

print("panjang list : ", len(topi_list))# langkah 3 : menampilkan jumlah elemen pada list

print(topi_list)

#apend dan insert
#contoh 1
angka =[177, 6, 8, 7]
print(len(angka))
print(angka)

#append
angka.append(4)
print(len(angka))
print(angka)

#insert
angka.insert(0, 222)
print(len(angka))
print(angka)

angka.insert(-1, 333)
print(len(angka))
print(angka)

#contoh 2
#kode 1
my_list = [] #membuat list kososng

for i in range(5):
    my_list.append(i + 1)

print(my_list)

#kode 2
my_list = []

for i in range(5):
    my_list.insert(0, i + 1)

print(my_list)

#menggunakan list
#contoh 1
my_list = [10, 8, 1, 3, 5]
total = 0

for i in range(len(my_list)):
    total += my_list[i]

print(total)

#contoh 2
my_list = [10, 8, 1, 3, 5]
total = 0

for i in my_list:
    total += i

print(total)

#list in  action 2
my_list = [10, 7, 8, 3, 4]
length = len(my_list)

for i in range(length // 2):
    my_list[i], my_list[length - i - 1] = my_list[length - i - 1], my_list[i]

print(my_list)
'''
#kuis 20
#langkah 1
exo = [] #membuat list kosong
print("Langkah 1: ", exo)

#langkah 2
exo.append(["Suho", "Kai", "Chanyeol", "Sehun"]) #menambahkan member exo ke dalam list
print("Langkah 2: ", exo)

#langkah 3
tambahan = ["DO", "Baekhyun", "Kris", "Lay", "Luhan", "Tao", "Chen"] #menambahkan member exo ke dalam list
for member in (tambahan):
    exo.append(member)
print("Langkah 3: ", exo)

#langkah 4
for member in ["Kris", "Luhan", "Tao"]: #menghapus kris, luhan, dan tao dari list
    exo.remove(member)

print("Langkah 4: ", exo)

#langkah 5
exo.insert(-2, "Xiumin") #memasukkan xiumin ke dalam urutan ke 3 dari belakang pada list
print("Langkah 5: ", exo)
print("Jumlah anggota exo: ", len(exo)) #menampilkan jumlah anggota exo
