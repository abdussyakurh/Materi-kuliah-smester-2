
x = 0
y = 1
z = 0
print (x == y )
print (x != y )
print (x > z )
print (x >= z )
print (y <= z )


# kuis 11
n = int(input("Masukkan angka: "))
x = 100
print(n >= x)
    

r = 10 #variabel r

if r == 10: #kondisi

    print("r sama dengan 10") #di eksekusi jika kondisi true

p = 10
if p < 5: #kondisi 1
    print("p lebih kecil dari 5") #di eksekusi jika kondisi 1 true
if p > 10: #kondisi 2
    print("p lebih besar dari 10") #di eksekusi jika kondisi 2 true
if p == 10: #kondisi 3
    print("p sama dengan 10") #di eksekusi jika kondisi 3 true


u = 10
if u < 10: #kondisi 1
    print("u lebih kecil dari 10") #di eksekusi jika kondisi  true
else:   
    print("u sama dengan atau lebih besar dari 10") #di eksekusi jika kondisi  true

x = 16
if x == 10:
    print( "x = 10")
elif x > 15:
    print ("x > 15")
elif x > 10:
    print("x > 10")
elif x > 5:
    print("x > 5")
else:
    print("x lebih kecil dari 5")


#membaca dua angka
angka_1 = int(input("Masukkan angka pertama: "))
angka_2 = int(input("Masukkan angka kedua: "))

#memilih angka yang besar
if angka_1 > angka_2:
    angka_besar = angka_1
else: angka_besar = angka_2

#print hasil
print("Angka terbesar adalah: ", angka_besar)


#membaca 3 angka
angka1 = int(input("Masukkan angka pertama: "))
angka2 = int(input("Masukkan angka kedua: "))
angka3 = int(input("Masukkan angka ketiga: "))

#memilih angka yang besar
if angka1 > angka2:
    if angka1 > angka3:
        angkaBesar = angka1
    else:
        angkaBesar = angka3
else:
    if angka2 > angka3:
        angkaBesar = angka2
    else:
        angkaBesar = angka3

#print hasil
print("Angka terbesar adalah: ", angkaBesar)


#membaca 3 angka
angkaI = int(input("Masukkan angka pertama: "))
angkaII = int(input("Masukkan angka kedua: "))
angkaIII = int(input("Masukkan angka ketiga: "))

#cek angka terbesar
angkaTerbesar = max(angkaI, angkaII, angkaIII)

#print hasil
print("Angka paling besar adalah: ", angkaTerbesar)

pendapatan = float(input("Masukkan jumlah pendapatan tahunan Anda: Rp "))
pajak = 0

# Logika Pajak Progresif
if pendapatan <= 60_000_000:
    # Lapis 1: 0 - 60 Juta (5%)
    pajak = pendapatan * 0.05
elif pendapatan <= 250_000_000:
    # Lapis 1 (5%) + Lapis 2 (15% dari sisanya)
    pajak = (60_000_000 * 0.05) + ((pendapatan - 60_000_000) * 0.15)
elif pendapatan <= 500_000_000:
    # Lapis 1 (5%) + Lapis 2 (15%) + Lapis 3 (25% dari sisanya)
    pajak = (60_000_000 * 0.05) + (190_000_000 * 0.15) + ((pendapatan - 250_000_000) * 0.25)
else:
    # Lapis 1 (5%) + Lapis 2 (15%) + Lapis 3 (25%) + Lapis 4 (30% dari sisanya)
    pajak = (60_000_000 * 0.05) + (190_000_000 * 0.15) + (250_000_000 * 0.25) + ((pendapatan - 500_000_000) * 0.30)

print("Pajak penghsilan yang harus anda bayar adalah: ", pajak, "rupiah")
