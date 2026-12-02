import os

from trapesium.core import hitung_keliling, hitung_luas

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Trapesium")
        print("--------------------")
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
                    sisi_atas = float(input("Masukkan nilai sisi atas: "))
                    sisi_bawah = float(input("Masukkan nilai sisi bawah: "))
                    kaki_kiri = float(input("Masukkan nilai kaki kiri: "))
                    kaki_kanan = float(input("Masukkan nilai kaki kanan: "))
                    print(f"Keliling trapesium = {hitung_keliling(sisi_atas, sisi_bawah, kaki_kiri, kaki_kanan)}")
                case 2:
                    sisi_atas = float(input("Masukkan nilai sisi atas: "))
                    sisi_bawah = float(input("Masukkan nilai sisi bawah: "))
                    tinggi = float(input("Masukkan nilai tinggi: "))
                    print(f"Luas trapesium = {hitung_luas(sisi_atas, sisi_bawah, tinggi)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")