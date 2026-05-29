def input_angka():
    while True:
        try:
            angka = float(input("Masukkan angka: "))
            return angka
        except ValueError:
            print("Input tidak valid. Harus berupa angka.")


hasil = input_angka()
print(hasil)