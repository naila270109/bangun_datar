import math


def hitung_luas(alas: float, tinggi: float) -> float:
    return 0.5 * alas * tinggi

def hitung_keliling(alas: float, tinggi: float) -> float:
    return alas + 2 * math.sqrt(tinggi ** 2 + (alas / 2) ** 2)