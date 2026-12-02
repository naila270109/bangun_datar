import os

from belah_ketupat.core import hitung_keliling, hitung_luas

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Belah Ketupat")
        print("------------------------")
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
                    diagonal_1 = float(input("Masukkan nilai diagonal 1: "))
                    diagonal_2 = float(input("Masukkan nilai diagonal 2: "))
                    print(f"Keliling belah ketupat = {hitung_keliling(diagonal_1, diagonal_2)}")
                case 2:
                    diagonal_1 = float(input("Masukkan nilai diagonal 1: "))
                    diagonal_2 = float(input("Masukkan nilai diagonal 2: "))
                    print(f"Luas belah ketupat = {hitung_luas(diagonal_1, diagonal_2)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")