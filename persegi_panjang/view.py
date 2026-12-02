import os
import subprocess

from persegi_panjang.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Persegi Panjang")
        print("--------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Keluar")

        pilihan: int = int(input("Masukkan opsi: "))

        if pilihan == 0:
            subprocess.run("clear")
            break
        if pilihan not in (1, 2):
            print("Pilihan tidak sesuai. Silakan ulangi lagi.")
            continue

        panjang: float = float(input("Masukkan nilai panjang: "))
        lebar: float = float(input("Masukkan nilai lebar: "))

        match pilihan:
            case 1:
                print(f"Keliling Persegi Panjang = {hitung_keliling(panjang, lebar)}")
            case 2:
                print(f"Luas Persegi Panjang = {hitung_luas(panjang, lebar)}")