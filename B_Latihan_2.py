print("======= Pembagian Dua Angka =======")
print("Rahmadi - 552010125009")


def pembagian():
    while True:
        try:
            a = float(input("Masukkan pembilang: "))
            b = float(input("Masukkan penyebut: "))

            hasil = a / b
            print("Hasil:", hasil)
            break

        except ValueError:
            print("Input harus berupa angka. silahkan coba lagi.")

        except ZeroDivisionError:
            print("Tidak boleh membagi dengan nol.silahkan coba lagi.")



pembagian()
# Program Pembagian Dua Angka
# Program ini meminta dua angka dari pengguna, yaitu pembilang dan penyebut. Program kemudian mencoba untuk membagi pembilang dengan penyebut. Jika pengguna memasukkan nilai yang tidak valid (bukan angka), program akan menampilkan pesan kesalahan. Jika pengguna mencoba untuk membagi dengan nol, program akan menampilkan pesan kesalahan yang sesuai. Hasil pembagian akan ditampilkan sebagai bilangan bulat.