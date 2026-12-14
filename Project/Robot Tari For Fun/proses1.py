import numpy as np
import math

def calculate_angle(a, b, c):
    """
    Menghitung sudut pada titik 'b' yang dibentuk oleh garis dari 'b' ke 'a' dan dari 'b' ke 'c'.

    Fungsi ini menggunakan numpy untuk mempermudah operasi vektor dan math.atan2
    untuk mendapatkan sudut yang akurat di semua kuadran.

    Returns:
        float: Mengembalikan nilai sudut dalam satuan derajat.
    """
    # Mengonversi input tuple/list ke format array numpy agar mudah dioperasikan
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    # Menghitung sudut (dalam radian) dari dua vektor:
    # Vektor 1: dari titik b ke c
    # Vektor 2: dari titik b ke a
    # Sudut di antara keduanya adalah selisih dari sudut masing-masing vektor.
    radians = math.atan2(c[1] - b[1], c[0] - b[0]) - math.atan2(a[1] - b[1], a[0] - b[0])

    # Mengonversi nilai sudut dari radian ke derajat
    angle = abs(radians * 180.0 / math.pi)

    # Memastikan sudut yang dihasilkan adalah sudut dalam (kurang dari 180 derajat)
    if angle > 180.0:
        angle = 360 - angle

    return angle


import mediapipe
import os

# Kode ini akan mencetak lokasi folder library mediapipe
print(os.path.dirname(mediapipe.__file__))