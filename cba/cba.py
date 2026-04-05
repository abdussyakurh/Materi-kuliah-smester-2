x=2
x *= 2
sheep=2
sheep +=30
print(x)
print(sheep)


secret_number = 21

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
        # Jika tebakan salah, cetak ejekan dan loop akan berulang
        print("hahaha! kamu nyangkut deh di Loop saya")