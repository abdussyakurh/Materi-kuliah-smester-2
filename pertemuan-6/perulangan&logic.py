'''
#contoh 1
while True:
    print("nyangkut di perulangan tak hingga")
    

#contoh 2
counter = 5
while counter >= 1:
    print(counter)
    counter -= 1

#perulangan dengan while
#membuat variabel untuk menyimpan jumlah angka genap dan ganjil
angka_genap = 0
angka_ganjil = 0

#membaca angka pertama
angka = int(input("Masukkan suatu angka atau ketik angka 0 untuk berhenti: "))

while angka != 0:#cek apakah angka tidak sama dengan 0
    if angka % 2 == 1:#menegceck apakah sisa bagi angka dengan 2 adalah 1
        angka_ganjil += 1
    else:
        angka_genap += 1

    #membaca angka selanjutnya
    angka = int(input("Masukkan suatu angka atau ketik angka 0 untuk berhenti: "))

#menampilkan total angka ganjil dan genap
print("Jumlah angka genap: ", angka_genap)
print("Jumlah angka ganjil: ", angka_ganjil)


#kuis 15
secret_number = 21
guess = 0
print(
"""
+==========================================+
| Selamat datang di game saya, muggle!     |
| masukkan suatu angka dan tebak           |
| angka berapa yang saya pilih             |
| untuk kamu.                              |
| Jadi, berapa angka rahasianya?           |
+==========================================+
""")


while guess != secret_number:#cek apakah angka tidak sama dengan secreet number
    guess = int(input("Jadi, berapa angka rahasianya? ")) 

    if guess != secret_number:#cek apakah angka tidak sama dengan secreet number
     print("hahaha ! kamu nyangkut deh di Loop saya")
   
print("Selamat, Mugggle! kamu bebas sekarang!")

#perulangan denngan while
i = 0
while i < 100:
    print (i)

    i += 1


#perulangan denngan for
for i in range(100):
    print (i)
    pass

#contoh 1

for a in range(11):
    print("nilai a saat ini adalah", a)

for b in range(2, 8):
    print("nilai b saat ini adalah", b)

for c in range(2, 8, 3):
    print("nilai c saat ini adalah", c)

for d in range(1, 1):
    print("nilai d saat ini adalah", d)

for e in range(2, 1):
    print("nilai e saat ini adalah", e)


#contoh 2
power = 1
for expo in range(4):
    print("2 pangkat", expo, "adalah", power)
    power *= 2
    
#contoh break
print("Instruksi break:")
for i in range(1,6):
    if i == 3:
        break
    print("Bagian ini ada di dalam loop.", i)
print("Bagian ini ada di luar loop.")

#contoh continue
print("Instruksi continue:")
for i in range(1,6):
    if i == 3:
        continue
    print("Bagian ini ada di dalam loop.", i)
print("Bagian ini ada di luar loop.")

#kuis 16
secret_number = 20

print(
"""
+==========================================+
| Selamat datang di game saya, muggle!     |
| masukkan suatu angka dan tebak           |
| angka berapa yang saya pilih             |
| untuk kamu.                              |
| Jadi, berapa angka rahasianya?           |
+==========================================+
""")

while True:
    guess = int(input("Jadi, berapa angka rahasianya? ")) 

    if guess == secret_number:
        # Jika tebakan benar, cetak selamat dan paksa keluar dari loop
        print("Selamat, Muggle! kamu bebas sekarang!")
        break 
    else:
        # Jika tebakan salah, cetak dan loop akan berulang
        print("hahaha! kamu nyangkut deh di Loop saya")

#kuis 17
#meminta user memasukkan suatu kata
user_word = input("Masukkan suatu kata: ")
#simpan kata tersebut ke variabel user_word
user_word = user_word.upper()

#perulangan
for kata in user_word:
    #mengecek huruf vokal
    if kata == "A":
        continue
    elif kata == "I":
        continue
    elif kata == "U":
        continue
    elif kata == "E":
        continue
    elif kata == "O":
        continue
    else:
        #print huruf konsonan
        print(kata)



#perulangan while dengan else 
i = 1
while i < 5:
    print(i)
    i += 1
else:
    print("else:", i)

#perulangan for dengan else 
for i in range(5):
    print(i)
else:
    print("else:", i)



#operasi logika
i = 7
j = not not i

print(j)


#Operasi logical vs. Bit pada python
g = 15
k = 22

log = g and k
print(log)

bit = g & k
print(bit)

logneg = not g
print(logneg)

bitneg = ~g
print(bitneg)

#Binary Shifting
var = 17
var_right = var >> 1
var_left = var << 2
print(var_left, var_right)
'''
#kuis 18
x = 4
y = 1

a = x & y
b = x | y
c = ~x 
d = x ^ 5
e = x >> 2
f = x << 2

print(a, b, c, d, e, f)




