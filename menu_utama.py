import os

import persegi.view
import jajar_genjang.view


def tampilkan_menu() -> None:
    while True:
        print("Kalkulator Bangun Datar")
        print("-----------------------")
        print("4. Persegi")
        print("5. Jajargenjang")
        print("0. Keluar")

        pilihan: int = int(input("Masukkan opsi: "))
