import subprocess

import belah_ketupat.view
import jajar_genjang.view
import lingkaran.view
import persegi.view
import persegi_panjang.view
import segi_enam.view
import segi_lima.view
import segitiga_kaki.view
import segitiga_siku.view
import segitiga_sisi.view
import trapesium.view


def clear() -> None:
    subprocess.run(["cmd", "/c", "cls"], check=False)


def tampilkan_menu() -> None:
    while True:
        print("Kalkulator Bangun Datar")
        print("-----------------------")
        print("1.  Persegi")
        print("2.  Persegi Panjang")
        print("3.  Segitiga Siku-Siku")
        print("4.  Segitiga Sama Sisi")
        print("5.  Segitiga Sama Kaki")
        print("6.  Jajar Genjang")
        print("7.  Belah Ketupat")
        print("8.  Trapesium")
        print("9.  Lingkaran")
        print("10. Segi Lima (Beraturan)")
        print("11. Segi Enam (Beraturan)")
        print("0.  Keluar")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                clear()
                persegi.view.tampilkan_submenu()
            case 2:
                clear()
                persegi_panjang.view.tampilkan_submenu()
            case 3:
                clear()
                segitiga_siku.view.tampilkan_submenu()
            case 4:
                clear()
                segitiga_sisi.view.tampilkan_submenu()
            case 5:
                clear()
                segitiga_kaki.view.tampilkan_submenu()
            case 6:
                clear()
                jajar_genjang.view.tampilkan_submenu()
            case 7:
                clear()
                belah_ketupat.view.tampilkan_submenu()
            case 8:
                clear()
                trapesium.view.tampilkan_submenu()
            case 9:
                clear()
                lingkaran.view.tampilkan_submenu()
            case 10:
                clear()
                segi_lima.view.tampilkan_submenu()
            case 11:
                clear()
                segi_enam.view.tampilkan_submenu()
            case 0:
                clear()
                print("Terima kasih")
                break
            case _:
                print("Pilihan tidak valid")