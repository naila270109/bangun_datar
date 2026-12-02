import math

def hitung_luas(diagonal_1: float, diagonal_2: float) -> float:
    return 0.5 * diagonal_1 * diagonal_2

def hitung_keliling(diagonal_1: float, diagonal_2: float) -> float:
    return 4 * math.sqrt((diagonal_1 / 2) ** 2 + (diagonal_2 / 2) ** 2)