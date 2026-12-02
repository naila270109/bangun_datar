import subprocess

from segitiga_siku.core import hitung_keliling_segitiga_sku, hitung_luas_segitiga_sku

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segitiga Siku-Siku")
        print("-----------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        if pilihan == 0:
            subprocess.run(["cmd", "/c", "cls"], check=False)
            break
        else:
            alas = float(input("Masukkan nilai alas: "))
            tinggi = float(input("Masukkan nilai tinggi: "))
            match pilihan:
                case 1:
                    print(f"Keliling Segitiga Siku-Siku = {hitung_keliling_segitiga_sku(alas, tinggi)}")
                case 2:
                    print(f"Luas Segitiga Siku-Siku = {hitung_luas_segitiga_sku(alas, tinggi)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")