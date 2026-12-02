import os

from jajar_genjang.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Jajargenjang")
        print("-----------------------")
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
                    sisi_miring = float(input("Masukkan nilai sisi miring: "))
                    print(f"Keliling jajargenjang = {hitung_keliling(alas, sisi_miring)}")
                case 2:
                    alas = float(input("Masukkan nilai alas: "))
                    tinggi = float(input("Masukkan nilai tinggi: "))
                    print(f"Luas jajargenjang = {hitung_luas(alas, tinggi)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")