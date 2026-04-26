def bandingkan_teks(file1_path, file2_path):
    try:
        with open(file1_path, 'r') as file1, open(file2_path, 'r') as file2:
            baris_f1 = file1.readlines()
            baris_f2 = file2.readlines()
            
            jumlah_baris = max(len(baris_f1), len(baris_f2))
            
            perbedaan_ditemukan = False
            
            print(f"{'='*50}")
            print(f"Membandingkan: {file1_path} dan {file2_path}")
            print(f"{'='*50}\n")

            for i in range(jumlah_baris):
                teks1 = baris_f1[i].strip() if i < len(baris_f1) else "[BARIS KOSONG / FILE SELESAI]"
                teks2 = baris_f2[i].strip() if i < len(baris_f2) else "[BARIS KOSONG / FILE SELESAI]"
                
                if teks1 != teks2:
                    perbedaan_ditemukan = True
                    print(f"Perbedaan pada baris {i + 1}:")
                    print(f"  File 1: {teks1}")
                    print(f"  File 2: {teks2}")
                    print("-" * 30)
            
            if not perbedaan_ditemukan:
                print("Hasil: Kedua file identik (tidak ada perbedaan).")
                
    except FileNotFoundError as e:
        print(f"Kesalahan: File tidak ditemukan. Pastikan nama file benar. ({e})")
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")

file_a = "file1.txt"
file_b = "file2.txt"

bandingkan_teks(file_a, file_b)