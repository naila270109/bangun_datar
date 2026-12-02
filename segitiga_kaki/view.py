import os

from segitiga_kaki.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segitiga Sama Kaki")
        print("-----------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        if pilihan == 0:
            os.system("cls")
            break
        else:
            match pilihan:
                case 1:
                    alas = float(input("Masukkan nilai alas: "))
                    tinggi = float(input("Masukkan nilai tinggi: "))
                    print(f"Keliling segitiga sama kaki = {hitung_keliling(alas, tinggi)}")
                case 2:
                    alas = float(input("Masukkan nilai alas: "))
                    tinggi = float(input("Masukkan nilai tinggi: "))
                    print(f"Luas segitiga sama kaki = {hitung_luas(alas, tinggi)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")