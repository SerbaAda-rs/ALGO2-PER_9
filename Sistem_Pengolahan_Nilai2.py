def main():
    # 1. MENU LOOP (Berjalan terus sampai pilih Keluar)
    while True:
        print("\n=== Sistem Pengolahan Nilai ===")
        print("1. Input dan Proses Nilai")
        print("2. Keluar")
        
        pilihan = input("Pilih menu (1 atau 2): ")

        if pilihan == '1':
            # --- INPUT MODULE (Unbreakable Loop) ---
            # Loop untuk memastikan input jumlah data valid (menangkap ValueError)
            while True:
                try:
                    jumlah_data = int(input("\nMasukkan jumlah data nilai: "))
                    break  # Sukses, keluar dari loop ini
                except ValueError:
                    print("Input harus berupa angka bulat!")
            
            total_nilai = 0
            
            # Loop untuk meminta input nilai sebanyak jumlah_data
            for i in range(jumlah_data):
                while True:
                    try:
                        # Nilai bisa berupa desimal, jadi menggunakan float
                        nilai = float(input(f"Masukkan nilai ke-{i+1}: "))
                        total_nilai += nilai
                        break  # Sukses, keluar dari loop ini
                    except ValueError:
                        print("Input tidak valid. Masukkan angka (contoh: 80 atau 85.5)!")
            
            # --- PROCESSING MODULE ---
            # Logika Matematika dan menangkap ZeroDivisionError
            try:
                # Menghitung Rata-rata
                rata_rata = total_nilai / jumlah_data
                
                print("\n=== Hasil Akhir ===")
                print(f"Total Nilai (Sigma): {total_nilai}")
                print(f"Rata-rata Nilai    : {rata_rata:.2f}")
                
            except ZeroDivisionError:
                # Menangkap error jika jumlah_data adalah 0 (pembagian dengan 0)
                print("\nError: Tidak bisa memproses data. Jumlah data adalah 0 sehingga terjadi pembagian dengan nol!")
                
        elif pilihan == '2':
            print("Keluar dari program. Terima kasih!")
            break  # Keluar dari Menu Loop utama
            
        else:
            print("Pilihan menu tidak valid, silakan coba lagi.")

if __name__ == "__main__":
    main()