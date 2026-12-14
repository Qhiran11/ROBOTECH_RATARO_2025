import cv2
import numpy as np
import random

# --- Daftar Nama Landmark (untuk tampilan yang lebih baik) ---
# (Ini opsional, tapi membuat output lebih mudah dibaca)
LANDMARK_NAMES = [
    "NOSE", "LEFT_EYE_INNER", "LEFT_EYE", "LEFT_EYE_OUTER", 
    "RIGHT_EYE_INNER", "RIGHT_EYE", "RIGHT_EYE_OUTER", "LEFT_EAR", 
    "RIGHT_EAR", "MOUTH_LEFT", "MOUTH_RIGHT", "LEFT_SHOULDER", 
    "RIGHT_SHOULDER", "LEFT_ELBOW", "RIGHT_ELBOW", "LEFT_WRIST", 
    "RIGHT_WRIST", "LEFT_PINKY", "RIGHT_PINKY", "LEFT_INDEX", 
    "RIGHT_INDEX", "LEFT_THUMB", "RIGHT_THUMB", "LEFT_HIP", 
    "RIGHT_HIP", "LEFT_KNEE", "RIGHT_KNEE", "LEFT_ANKLE", 
    "RIGHT_ANKLE", "LEFT_HEEL", "RIGHT_HEEL", "LEFT_FOOT_INDEX", "RIGHT_FOOT_INDEX"
]

LANDMARK_KOORDINATES = [(0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), 
                        (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), 
                        (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), 
                        (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)]



# Ukuran frame video
lebar_frame = 800
tinggi_frame = 600
a = 15

while True:

    frame = np.zeros((550, 470, 3), dtype="uint8")
    for i in range(33):
        nama_landmark = LANDMARK_NAMES[i]
        koordinat_landmark = LANDMARK_KOORDINATES[i]
        teks = f"{nama_landmark}: {koordinat_landmark}"
        cv2.putText(frame, teks, (10, a), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        a += 15
        if i == 32:
            a = 15
    

        

    # Tampilkan frame yang sudah digambari
    cv2.imshow("Visualisasi Koordinat Landmark", frame)

    # Tunggu tombol 'q' untuk keluar
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

# Tutup semua jendela
cv2.destroyAllWindows()