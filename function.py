# def hai():
#     print ("halo")
# hai()

# denganparameter
# def salam(nama):
#     print("halo", nama)
# salam("tb")

# dengan banyak parameter
# def data(nama, umur):
#     print("nama:", nama)
#     print("umur:", umur)
# data("cil", 17)

# denganreturn
# def tambah(a, b):
#     return a + b
# hasil = tambah(5, 3)
# print(hasil)

# def luas_persegi(s):
#     return s * s
# hasil = luas_persegi(4)
# print(hasil + 10)

# def hitung_gaji(gaji_pokok, bonus):
#     return gaji_pokok + bonus
# gaji_bibiw = hitung_gaji(3000000, 500000)
# pajak = gaji_bibiw * 0.1

# print("gaji bersih:", gaji_bibiw - pajak)

# def rata_rata(nilai1, niali2, nilai3):
#     return(nilai1 + niali2 + nilai3) / 3
# hasil = rata_rata(80, 90, 100)
# print("rata-rata", hasil)

def login(username, password):
    if username == "admin" and password == "123":
        return "login berhasil"
    else:
        return "login gagal"
print(login("admin", "123"))
print(login("admin", "321"))



