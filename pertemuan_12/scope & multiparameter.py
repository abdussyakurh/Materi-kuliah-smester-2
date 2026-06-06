#variabel di dalam fungsi
'''def penjumlahan(x):
    bilangan = 7
    return x + 7
print(penjumlahan(4))
print(bilangan) 
#ini eror karna parameter fungsi tidak bisa di akses dari luar fungsi
'''
#variabel di luar fungsi contoh 1
bilangan = 2
def perkalian_bilangan(x):
    return x * bilangan

print(perkalian_bilangan(7))

#variabel di luar fungsi contoh 2
def perkalian_bilangan(x):
    bilangan = 5
    return x*bilangan

print(perkalian_bilangan(7))

#variabel di luar fungsi contoh 3
def perkalian_bilangan(x):
    bilangan = 7
    return x*bilangan

bilangan = 3
print(perkalian_bilangan(7))

#variabel global
bilangan = 2
print(bilangan)

def return_bilangan():
    global bilangan
    bilangan = 5
    return bilangan

print(return_bilangan())
print(bilangan)

#kuis imt
def hitung_imt(berat, tinggi):

    imt = berat / (tinggi ** 2)
    return imt

berat = float(input("Masukkan berat badan Anda (dalam kg): "))
tinggi = float(input("Masukkan tinggi badan Anda (dalam meter): "))

# Menghitung IMT dengan memanggil fungsi
index_massa_tubuh = hitung_imt(berat, tinggi)
kategori = ["Normal", "Gemuk", "Obesitas"]

# Mengkategorikan nilai IMT yang sudah didapat
if index_massa_tubuh < 25.0:
    print("Index massa tubuh anda adalah", round(index_massa_tubuh, 2), "termasuk kategori", kategori[0])
elif index_massa_tubuh < 30.0:
    print("Index massa tubuh anda adalah", round(index_massa_tubuh, 2), "termasuk kategori", kategori[1])
else:
    print("Index massa tubuh anda adalah", round(index_massa_tubuh, 2), "termasuk kategori", kategori[2], ". Anda harus diet!")

#fungsi segitiga 1
def cek_segitiga(a,b,c):
    if a + b <= c:
        return False
    if b + c <= a:
        return False
    if c + a <= b:
        return False
    return True

print(cek_segitiga(1,1,1))
print(cek_segitiga(1,1,3))



#fungsi segitiga 2
def cek_segitiga(a,b,c):
    if a + b <= c or b + c <= a or c + a <= b:
        return False
    return True

print(cek_segitiga(1,1,1))
print(cek_segitiga(1,1,3))

#fyngsi segitiga 3
def cek_segitiga(a,b,c):
    return a + b > c and b + c > a and c + a > b

print(cek_segitiga(1,1,1))
print(cek_segitiga(1,1,3))

#kuis faktorial
def faktorial(n):
    if n < 0:
        return None
    if n < 2:
        return 1
        
    hasil = 1
    for i in range(1, n + 1):
        hasil *= i
    return hasil

n = int(input("Masukkan nilai yang ingin di faktorial: "))
print(n, "! = ", faktorial(n))

#kuis fibonaci
def fibonacci(n):
    if n < 1:
        return None
    if n < 3:
        return 1
    
    elem_1 = elem_2 = 1
    hasil_jumlah = 0  # untuk menampung hasil dari penjumlahan 2 elemen
    
    for i in range(3, n + 1):
        hasil_jumlah = elem_1 + elem_2  # Proses jumlah
        elem_1 = elem_2                 # Tukar elemen
        elem_2 = hasil_jumlah           # Tukar elemen
        
    return hasil_jumlah

for i in range(1, 10):
    print(i, "->", fibonacci(i))


#rekursif faktorial
def faktorial_rekursif(n):
    if n < 0:
        return None
    if n < 2:
        return 1
    return n * faktorial_rekursif(n-1)

n = int(input("Masukkan nilai yang ingin di faktorial: "))
print(n, "! = ", faktorial_rekursif(n))

#rekursif fibonaci
def fibonacci_rekursif(n):
    if n < 1:
        return None
    if n < 3:
        return 1
    return fibonacci_rekursif(n-1) + fibonacci_rekursif(n-2)

for i in range(1, 10):
    print(i, "->", fibonacci_rekursif(i))
