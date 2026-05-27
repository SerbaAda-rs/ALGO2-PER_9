import os 

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


print("Program Validasi Input Angka")
print("Rahmadi - 552010125009")

def input_angka():
    while True:
        try:
            angka = float(input("Masukkan angka: "))
            return angka
        except ValueError:
            print("Input tidak valid. Harus berupa angka.")

hasil = input_angka()
print("Angka yang dimasukkan:", hasil)


# Program Validasi Input Angka
# Program ini meminta angka dari pengguna dan memvalidasi input tersebut. Jika pengguna memasukkan nilai yang tidak valid (bukan angka), program akan menampilkan pesan kesalahan dan meminta input ulang hingga pengguna memasukkan angka yang benar.