
#fungsi input
print("Tell me anything...")
anything = input()
print("Hmm...", anything, "...really?")

#input dengan argumen
anything = input("Tell me anything...")
print("Hmm...", anything, "...really?")

#input dengan tipe data string
anything = input("Enter a number: ")
something = anything ** 2.0
print(anything3, "to the power of 2 is",something)

#conversion 1
anything = float(input("Enter a number: "))
something = anything ** 2.0
print(anything, "to the power of 2 is",something)

#conversion 2
leg_a = float(input("Input first leg length: "))
leg_b = float(input("Input second leg length: "))
hypo = (leg_a ** 2 + leg_b ** 2) ** .5
print("Hypotenuse length is: ", hypo)


#conversion 3
leg_a = float(input("Input first leg length: "))
leg_b = float(input("Input second leg length: "))
print("Hypotenuse length is: ", (leg_a ** 2 + leg_b ** 2) ** .5)

#operator string kontekatenasi
fnam = input("May I have your first name, please? ")
lnam = input("May I have your last name, please? ")
print("Thank you.")
print("\nYour name is " + fnam + " " + lnam + ".")


#operator replikasi
print("+" + 10 * "-" + "+")
print(("|" + " " * 10 + "|\n") * 5, end="")
print("+" + 10 * "-" + "+")


#menampilkan tipe data
x = input("Enter a number: ")
print(type(x))


#kuis 7
#  input nilai
a = float(input("Masukkan nilai a: "))
b = float(input("Masukkan nilai b: "))

#  Menampilkan output hasil operasi matematika
print("Hasil Penjumlahan:", a + b)
print("Hasil Pengurangan:", a - b)
print("Hasil Pembagian:", a / b)
print("Hasil Perkalian:", a * b)

#print kalimat
print("Selamat kamu sudah pintar matematika")


#kuis 8
# Membuat input  x
x = float(input("Masukkan nilai x: "))

# persamaan 
y = 1.0 / (x + (1.0 / (x + (1.0 / (x + (1.0 / x))))))

# Menampilkan hasil dari variabel y
print("Hasil dari variabel y adalah:", y)


#kuis 9
# membuat input
jam = int(input("Waktu mulai (jam): "))
menit = int(input("Waktu mulai (menit): "))
durasi = int(input("Durasi Acara (menit): "))

# total keseluruhan menit 
total_menit = menit + durasi

# Menghitung tambahan jam dari total menit
tambahan_jam = total_menit // 60

# Menghitung sisa menit setelah diambil jamnya
menit_akhir = total_menit % 60

# Menghitung jam akhir 
jam_akhir = (jam + tambahan_jam) % 24

# print hasil
print(f"Acara tersebut akan berakhir pukul {jam_akhir}:{menit_akhir}")
