def main():
    nama_file = "soal.txt"
    print(f"nama file: {nama_file}")
    
    try:
        with open(nama_file, 'r') as file:
            for baris in file:
                if "||" in baris:
                    bagian = baris.split("||")
                    pertanyaan = bagian[0].strip()
                    jawaban_benar = bagian[1].strip()
                    
                    print(pertanyaan)
                    
                    jawaban_user = input("Jawab: ").strip()
                    
                    if jawaban_user.lower() == jawaban_benar.lower():
                        print("Jawaban benar!")
                    else:
                        print("Jawaban salah!")
                    print()
                    
    except FileNotFoundError:
        print(f"Error: File '{nama_file}' tidak ditemukan!")

if __name__ == "__main__":
    main()