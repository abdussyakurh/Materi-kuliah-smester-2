#return tanpa ekspresi
from mimetypes import guess_all_extensions
def selamat_ulang_tahun(harapan=True):
    print("Tiga...", "\n" "Dua...", "\n" "Satu...")
 
    if harapan:
        print("Selamat ulang tahun!")
    return

selamat_ulang_tahun()#pemanggilan tanpa argumen
print("\n")
selamat_ulang_tahun(False)#pemanggilan dengan argumen

#Return dengan ekspresi: menyimpan nilai yang di return ke dalam variabel
def fungsi_malas():
    return 123

x = fungsi_malas()
print("Hasil dari fungsi malas adalah ", x)

#Return dengan ekspresi: mengabaikan nilai yang di return dari fungsi
def fungsi_malas():
    print("aku lagi mode malas")
    return 123

print("Mata kuliah ini seru banget!")
fungsi_malas()
print("Mata kuliah ini boring banget...")

#keywoed none
def fungsi_aneh(n):
    if n % 2 == 0:
        return True

print(fungsi_aneh(12))
print(fungsi_aneh(13))

#List sebagai argument dari fungsi
def penjumlahan_list(lst):
    s = 0

    for elemen in lst:
        s += elemen

    return s

print(penjumlahan_list([10, 13, 15]))

#List sebagai hasil dari fungsi
def fungsi_list_aneh(n):
    list_aneh = []

    for i in range(0, n):
        list_aneh.insert(0,i)

    return list_aneh

print(fungsi_list_aneh(7))

#kuis 23
def tahun_kabisat(tahun):

    if (tahun % 400 == 0) or (tahun % 4 == 0 and tahun % 100 != 0):
        return True
    else:
        return False

data_uji = [1900, 2000, 2016, 1987]
data_hasil = [False, True, True, False]

for i in range(len(data_uji)):
    th= data_uji[i]
    print(th,"->", end=" ")
    hasil = tahun_kabisat(th)

    if hasil == data_hasil[i]:
        print("Ok")
    else:
        print("Gagal")

#kuis 24
def tahun_kabisat(tahun):

    if (tahun % 400 == 0) or (tahun % 4 == 0 and tahun % 100 != 0):
        return True
    else:
        return False

def hari_di_dalam_bulan(tahun, bulan):
    if bulan == 2:
        return 29 if tahun_kabisat(tahun) else 28
    elif bulan in [4, 6, 9, 11]:
        return 30
    else:
        return 31

data_uji = [1900, 2000, 2016, 1987]
data_bulan = [2, 2, 2, 1, 11]
data_hasil = [28, 29, 31, 30]

for i in range(len(data_uji)):
    thn = data_uji[i]
    bln = data_bulan[i]
    print(thn, bln, "->", end=" ")
    hasil = hari_di_dalam_bulan(thn, bln)

    if hasil == data_hasil[i]:
        print("Ok")
    else:
        print("Gagal")

#kuis 25
def tahun_kabisat(tahun):
    return (tahun % 400 == 0) or (tahun % 4 == 0 and tahun % 100 != 0)

def hari_di_dalam_bulan(tahun, bulan):
    if bulan < 1 or bulan > 12:
        return None
    hari_bulan = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if bulan == 2 and tahun_kabisat(tahun):
        return 29
    return hari_bulan[bulan - 1]

def hari_dalam_tahun(tahun, bulan, hari):
    # 1. Validasi Input
    # Cek apakah tahun, bulan, dan hari valid
    max_hari = hari_di_dalam_bulan(tahun, bulan)
    
    if max_hari is None or hari < 1 or hari > max_hari:
        return None
    
    # 2. Hitung jumlah hari
    total_hari = 0
    for m in range(1, bulan):
        total_hari += hari_di_dalam_bulan(tahun, m)
    
    total_hari += hari
    return total_hari

# --- Bagian Pengujian (Test) ---
data_uji_tahun = [2000, 2016, 1987, 2021]
data_uji_bulan = [12, 2, 1, 13] # 13 adalah data tidak valid
data_uji_hari = [31, 29, 15, 1]
data_hasil = [366, 60, 15, None]

for i in range(len(data_uji_tahun)):
    th = data_uji_tahun[i]
    bl = data_uji_bulan[i]
    hr = data_uji_hari[i]
    
    print(f"{th}-{bl}-{hr} ->", end=" ")
    hasil = hari_dalam_tahun(th, bl, hr)
    
    if hasil == data_hasil[i]:
        print("Ok")
    else:
        print(f"Gagal (Hasil: {hasil})")

#kuis 26
def cek_prima(bilangan):
# Bilangan prima harus lebih besar dari 1
    if bilangan <= 1:
        return False
    
    # Cek apakah ada angka yang bisa membagi habis bilangan tersebut
    # Kita mulai dari 2 sampai akar kuadrat dari bilangan (atau bilangan itu sendiri)
    for i in range(2, int(bilangan**0.5) + 1):
        if bilangan % i == 0:
            return False # Jika habis dibagi angka lain, bukan prima
            
    return True # Jika tidak ada yang bisa membagi, berarti prima

for i in range(1,20):
    if cek_prima(i + 1):
        print(i + 1, end=" ")
print()

#kuis 27
def cek_prima(bilangan):
# Bilangan prima harus lebih besar dari 1
    if bilangan <= 1:
        return False
    
    # Cek apakah ada angka yang bisa membagi habis bilangan tersebut
    # Kita mulai dari 2 sampai akar kuadrat dari bilangan (atau bilangan itu sendiri)
    for i in range(2, int(bilangan**0.5) + 1):
        if bilangan % i == 0:
            return False # Jika habis dibagi angka lain, bukan prima
            
    return True # Jika tidak ada yang bisa membagi, berarti prima

for i in range(1,20):
    if cek_prima(i + 1):
        print(i + 1, end=" ")
print()

#kuis 28
def Liter100km_ke_mpg(liter):
   # 100 km dikonversi ke mil
    mil = 100 / 1.609344
    # Jumlah liter dikonversi ke galon
    galon = liter / 3.785411784
    return mil / galon

def mpg_ke_liter100km(mil):
   # 1 galon dikonversi ke liter
    liter = 3.785411784
    # jumlah mil dikonversi ke km, lalu dibagi 100 untuk mendapatkan satuan 'per 100km'
    km100 = (mil * 1.609344) / 100
    return liter / km100

print(Liter100km_ke_mpg(3.9))
print(Liter100km_ke_mpg(7.5))
print(Liter100km_ke_mpg(10.))
print(mpg_ke_liter100km(60.3))
print(mpg_ke_liter100km(31.4))
print(mpg_ke_liter100km(23.5))