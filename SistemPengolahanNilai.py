print("Sistem Pengolahan Nilai")
print("Rahmadi - 552010125009")



while True:

    try:
        nilai = float(input("Masukkan nilai: "))

        if nilai < 0 or nilai > 100:
            print("Nilai harus 0-100")
            continue
        hasil = 10 / nilai

        print("Hasil:", int(hasil))

    except ValueError:
        print("Input harus berupa angka.")

    except ZeroDivisionError:
        print("Nilai tidak boleh nol.")

    pilihan = input("Apakah ingin memasukkan nilai lagi? (y/n): ")

    if pilihan.lower() != 'y':
        break

        