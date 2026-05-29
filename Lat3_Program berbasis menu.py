def input_data(data): 
    try: 
        nilai = float(input("Masukkan nilai: ")) 
        data.append(nilai) 
    except ValueError: 
        print("Input tidak valid.") 
 
def hitung_rata(data): 
    if len(data) == 0: 
        print("Data kosong.") 
    else: 
        print("Rata-rata:", sum(data) / len(data)) 
 
def tampilkan_data(data): 
    print("Data:", data) 
 
def menu(): 
    data = [] 
    while True: 
        print("\n1. Input Nilai") 
        print("2. Hitung Rata-rata")
        print("3. Tampilkan Data") 
        print("4. Keluar") 
 
        pilihan = input("Pilih menu: ") 
 
        if pilihan == "1": 
            input_data(data) 
        elif pilihan == "2": 
            hitung_rata(data) 
        elif pilihan == "3": 
            tampilkan_data(data) 
        elif pilihan == "4": 
            break 
        else: 
            print("Pilihan tidak valid.") 
 
menu()