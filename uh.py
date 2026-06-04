##Luas Persegi Panjang
panjang = int(input("Panjang: "))
lebar = int(input("Lebar: "))

luas = panjang * lebar
print("Luas persegi panjang =", luas)
##2. Cek Bilangan Genap/Ganjil
angka = int(input("Masukkan angka: "))

if angka % 2 == 0:
    print("Bilangan genap")
else:
    print("Bilangan ganjil")
##3. Total Belanja
harga = int(input("Harga barang: "))
jumlah = int(input("Jumlah barang: "))

total = harga * jumlah
print("Total belanja =", total)
##4. Status Lulus
nilai = int(input("Nilai: "))

if nilai >= 75:
    print("Status: LULUS")
else:
    print("Status: TIDAK LULUS")
##5. Login Sederhana
username = input("Username: ")
password = input("Password: ")

if username == "admin" and password == "12345":
    print("Login berhasil")
else:
    print("Login gagal")
##6. Angka 1–10 (for)
for i in range(1, 11):
    print(i)
##7. Angka 10–1 (while)
i = 10

while i >= 1:
    print(i)
    i -= 1
##8. Bilangan Genap 1–20
for i in range(2, 21, 2):
    print(i)
##9. Function Penjumlahan
def tambah(a, b):
    return a + b

hasil = tambah(10, 15)
print("Hasil penjumlahan =", hasil)
##10. Function Luas Lingkaran
def luas_lingkaran(r):
    return 3.14 * r * r

print("Luas lingkaran =", luas_lingkaran(5))
##11. Kalkulator Sederhana
a = int(input("Angka pertama: "))
b = int(input("Angka kedua: "))
operator = input("Operator (+,-,*,/): ")

if operator == "+":
    print(a + b)
elif operator == "-":
    print(a - b)
elif operator == "*":
    print(a * b)
elif operator == "/":
    print(a / b)
else:
    print("Operator tidak valid")
##12. Cek Boleh Voting
umur = int(input("Umur: "))

if umur >= 17:
    print("Boleh voting")
else:
    print("Belum boleh voting")
##13. Rata-rata 3 Nilai
n1 = int(input("Nilai 1: "))
n2 = int(input("Nilai 2: "))
n3 = int(input("Nilai 3: "))

rata = (n1 + n2 + n3) / 3
print("Rata-rata =", rata)
##14. Password Minimal 8 Karakter
password = input("Masukkan password: ")

if len(password) >= 8:
    print("Password valid")
else:
    print("Password kurang dari 8 karakter")
##15. Diskon Belanja
total = int(input("Total belanja: "))

if total > 100000:
    print("Anda mendapat diskon")
else:
    print("Tidak mendapat diskon")
##16. Cetak Nama n Kali
nama = input("Nama: ")
n = int(input("Jumlah pengulangan: "))

for i in range(n):
    print(nama)
##17. Tabel Perkalian
angka = int(input("Masukkan angka: "))

for i in range(1, 11):
    print(f"{angka} x {i} = {angka*i}")
##18. Jumlah Angka 1 Sampai n
n = int(input("Masukkan n: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Jumlah total =", total)
##19. Bilangan Terbesar dari 3 Angka
a = int(input("Angka 1: "))
b = int(input("Angka 2: "))
c = int(input("Angka 3: "))

terbesar = max(a, b, c)

print("Bilangan terbesar =", terbesar)
##20. Menu Sederhana
print("1. Tambah")
print("2. Kurang")
print("3. Keluar")

pilihan = input("Pilih menu: ")

if pilihan == "1":
    print("Menu dipilih: Tambah")
elif pilihan == "2":
    print("Menu dipilih: Kurang")
elif pilihan == "3":
    print("Keluar")
else:
    print("Pilihan tidak valid")
##21. Cek Tahun Kabisat
tahun = int(input("Masukkan tahun: "))

if (tahun % 400 == 0) or (tahun % 4 == 0 and tahun % 100 != 0):
    print("Tahun kabisat")
else:
    print("Bukan tahun kabisat")
##22. Konversi Jam ke Menit
jam = int(input("Masukkan jam: "))

menit = jam * 60

print(menit, "menit")
##23. Hitung BMI
berat = float(input("Berat badan (kg): "))
tinggi = float(input("Tinggi badan (m): "))

bmi = berat / (tinggi ** 2)

print("BMI =", round(bmi, 1))
##24. Luas dan Keliling Persegi
sisi = int(input("Sisi: "))

luas = sisi * sisi
keliling = 4 * sisi

print("Luas =", luas)
print("Keliling =", keliling)
##25. Cek Positif, Negatif, atau Nol
angka = int(input("Masukkan angka: "))

if angka > 0:
    print("Bilangan positif")
elif angka < 0:
    print("Bilangan negatif")
else:
    print("Bilangan nol")
##26. Simulasi ATM Sederhana
saldo = 1000000

print("1. Cek Saldo")
print("2. Tarik Saldo")
print("3. Keluar")

pilihan = input("Pilih menu: ")

if pilihan == "1":
    print("Saldo =", saldo)

elif pilihan == "2":
    tarik = int(input("Jumlah tarik: "))

    if tarik <= saldo:
        saldo -= tarik
        print("Saldo berhasil ditarik")
        print("Sisa saldo =", saldo)
    else:
        print("Saldo tidak cukup")

else:
    print("Keluar")
##27. Faktorial
n = int(input("Masukkan angka: "))
faktorial = 1

for i in range(1, n + 1):
    faktorial *= i

print("Faktorial =", faktorial)
## Menghitung Jumlah Huruf
kata = input("Masukkan kata: ")

print("Jumlah huruf =", len(kata))
## Cek Palindrome
kata = input("Masukkan kata: ")

if kata == kata[::-1]:
    print("Palindrome")
else:
    print("Bukan palindrome")
## Game Tebak Angka
angka_rahasia = 7

tebakan = int(input("Tebak angka (1-10): "))

if tebakan == angka_rahasia:
    print("Selamat tebakan benar!")
else:
    print("Tebakan salah")