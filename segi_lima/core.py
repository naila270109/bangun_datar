import math


def hitung_luas(sisi: float) -> float:
    return (math.sqrt(5 * (5 + 2 * math.sqrt(5))) / 4) * sisi ** 2

def hitung_keliling(sisi: float) -> float:
    return 5 * sisi