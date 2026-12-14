import cv2
import mediapipe as mp
import serial
import struct
import time
import numpy as np
import math
import keyboard
import os


def welcome():
    if os.name == 'nt':
        _ = os.system('cls')
    print("    ██╗    ██╗███████╗██╗      ██████╗ ██████╗ ███╗   ███╗███████╗")
    time.sleep(0.5)
    print("    ██║    ██║██╔════╝██║     ██╔════╝██╔═══██╗████╗ ████║██╔════╝")
    time.sleep(0.5)
    print("    ██║ █╗ ██║█████╗  ██║     ██║     ██║   ██║██╔████╔██║█████╗  ")
    time.sleep(0.5)
    print("    ██║███╗██║██╔══╝  ██║     ██║     ██║   ██║██║╚██╔╝██║██╔══╝  ")
    time.sleep(0.5)
    print("    ╚███╔███╔╝███████╗███████╗╚██████╗╚██████╔╝██║ ╚═╝ ██║███████╗")
    time.sleep(0.5)
    print("    ╚══╝╚══╝ ╚══════╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝     ╚═╝╚══════╝")
    time.sleep(0.5)
    print("=====================================================================")
    print(f"OPENCM = {OPENCM}")




# Inisialisasi MediaPipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=False,
                    model_complexity=1,
                    smooth_landmarks=True,
                    min_detection_confidence=0.5,
                    min_tracking_confidence=0.5)
mp_drawing = mp.solutions.drawing_utils

# --- KONFIGURASI ---
ARDUINO_PORT = 'COM27'
BAUD_RATE = 115200
OPENCM = False
try:
    print(f"Mencoba terhubung ke {ARDUINO_PORT}...")
    arduino = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)
    OPENCM = True
    print("Terhubung. Mulai mengirim data...")
except serial.SerialException as e:
    print(f"[ERROR] Gagal membuka port serial: {e}")




#========== Buka webcam ================
cap = cv2.VideoCapture(0)
#========== derjat tiap servo =================

servo = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
format_string = '>' + 'h' * 16 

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

welcome()

"""
# --- Wajah ---
NOSE = 0
LEFT_EYE_INNER = 1
LEFT_EYE = 2
LEFT_EYE_OUTER = 3
RIGHT_EYE_INNER = 4
RIGHT_EYE = 5
RIGHT_EYE_OUTER = 6
LEFT_EAR = 7
RIGHT_EAR = 8
MOUTH_LEFT = 9
MOUTH_RIGHT = 10

# --- Lengan Kiri ---
LEFT_SHOULDER = 11
LEFT_ELBOW = 13
LEFT_WRIST = 15
LEFT_PINKY = 17
LEFT_INDEX = 19
LEFT_THUMB = 21

# --- Lengan Kanan ---
RIGHT_SHOULDER = 12
RIGHT_ELBOW = 14
RIGHT_WRIST = 16
RIGHT_PINKY = 18
RIGHT_INDEX = 20
RIGHT_THUMB = 22

# --- Badan ---
LEFT_HIP = 23
RIGHT_HIP = 24

# --- Kaki Kiri ---
LEFT_KNEE = 25
LEFT_ANKLE = 27
LEFT_HEEL = 29
LEFT_FOOT_INDEX = 31

# --- Kaki Kanan ---
RIGHT_KNEE = 26
RIGHT_ANKLE = 28
RIGHT_HEEL = 30
RIGHT_FOOT_INDEX = 32
"""

a = 15

LANDMARK_NAMES = ["00 HIDUNG", "01 MATA_KIRI_DALAM", "02 MATA_KIRI", "03 MATA_KIRI_LUAR", "04 MATA_KANAN_DALAM", "05 MATA_KANAN", "06 MATA_KANAN_LUAR", "07 TELINGA_KIRI", "08 TELINGA_KANAN", "09 MULUT_KIRI", "10 MULUT_KANAN", "11 BAHU_KIRI", "12 BAHU_KANAN", "13 SIKU_KIRI", "14 SIKU_KANAN", "15 PERGELANGAN_TANGAN_KIRI", "16 PERGELANGAN_TANGAN_KANAN", "17 KELINGKING_KIRI", "18 KELINGKING_KANAN", "19 TELUNJUK_KIRI", "20 TELUNJUK_KANAN", "21 JEMPOL_KIRI", "22 JEMPOL_KANAN", "23 PINGGUL_KIRI", "24 PINGGUL_KANAN", "25 LUTUT_KIRI", "26 LUTUT_KANAN", "27 PERGELANGAN_KAKI_KIRI", "28 PERGELANGAN_KAKI_KANAN", "29 TUMIT_KIRI", "30 TUMIT_KANAN", "31 JARI_TELUNJUK_KAKI_KIRI", "32 JARI_TELUNJUK_KAKI_KANAN"]
LANDMARK_KOORDINATES = [(0, 0, 0)] * 33


while cap.isOpened():
    success, image_frame = cap.read()
    if not success:
        print("Tidak dapat membaca dari webcam.")
        break

    # Balik gambar dan konversi warna
    image_frame_flipped = cv2.flip(image_frame, 1)
    image_rgb = cv2.cvtColor(image_frame_flipped, cv2.COLOR_BGR2RGB)

    # Proses deteksi pose
    results = pose.process(image_rgb)

    # Siapkan gambar untuk ditampilkan
    image_bgr = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)
    image_height, image_width, _ = image_bgr.shape

    # --- PERHITUNGAN KOORDINAT X DAN Y ---
    if results.pose_landmarks:
        try:
            landmarks = results.pose_landmarks.landmark
            for i in range(33):
                koordinat_landmark = landmarks[i]
                LANDMARK_KOORDINATES[i] = (int(koordinat_landmark.x * image_width), int(image_height * (1 - koordinat_landmark.y)), int(10 * koordinat_landmark.z))
                if LANDMARK_KOORDINATES[i][0] < 0 or LANDMARK_KOORDINATES[i][1] < 0:
                    LANDMARK_KOORDINATES[i] = (0, 0, 0)
            
            # --- PERHITUNGAN BARU: PUTARAN LEHER ---
            # 1. Ambil landmark untuk bahu, dan hidung
            l_shoulder_lm = landmarks[11] # LEFT_SHOULDER
            r_shoulder_lm = landmarks[12] # RIGHT_SHOULDER
            nose_lm = landmarks[0] # NOSE

            # 2. Hitung titik tengah antara kedua bahu sebagai referensi torso
            shoulder_mid_x = (l_shoulder_lm.x + r_shoulder_lm.x) / 2

            # 3. Hitung perbedaan horizontal antara hidung dan tengah bahu
            # Ini memberikan indikasi seberapa jauh kepala berputar ke kiri atau kanan
            horizontal_diff = nose_lm.x - shoulder_mid_x

            raw_min = -0.15  # Perkiraan untuk melihat full ke kanan
            raw_max = 0.15   # Perkiraan untuk melihat full ke kiri
            
            # Menggunakan np.interp untuk pemetaan yang lebih bersih dan aman
            servo_leher = np.interp(horizontal_diff, [raw_min, raw_max], [180, 0])
            servo_leher = int(np.clip(servo_leher, 0, 180))

            mouth_l_lm = landmarks[9] # MOUTH_LEFT
            mouth_r_lm = landmarks[10] # MOUTH_RIGHT

            # Gunakan koordinat Y yang dinormalisasi untuk perhitungan yang stabil
            mouth_mid_y = (mouth_l_lm.y + mouth_r_lm.y) / 2
            shoulder_mid_y = (l_shoulder_lm.y + r_shoulder_lm.y) / 2
            
            # Hitung perbedaan vertikal antara bahu dan mulut
            vertical_diff = shoulder_mid_y - mouth_mid_y
            
            # Kalibrasi: Sesuaikan nilai-nilai ini untuk gerakan tunduk/terangkat
            raw_min_angguk = 0.15  # Perkiraan untuk posisi paling tunduk
            raw_max_angguk = 0.21  # Perkiraan untuk posisi paling terangkat

            servo_leher_angguk = np.interp(vertical_diff, [raw_min_angguk, raw_max_angguk], [180, 0])
            servo_leher_angguk = int(np.clip(servo_leher_angguk, 0, 180))
            
            servo[0] = servo_leher
            servo[1] = servo_leher_angguk

        except Exception as e:
            LANDMARK_KOORDINATES[13] = (0, 0)  # Reset koordinat siku jika terjadi kesalahan
            pass # Lewati jika ada landmark yang tidak terlihat
    
    # servo[6] = LANDMARK_KOORDINATES[13][1]
    """ 
    0 leher 1
    1 leher 2
    2 
    3 
    4 
    5 servo pergelangan kanan 1
    6 servo bahu kanan 1 
    7 servo siku_kanan
    8 servo bahu kiri 1
    9 servo siku kiri
    10 servo pergelangan kiri 1
    """
    
    servo[5] = calculate_angle(LANDMARK_KOORDINATES[13], LANDMARK_KOORDINATES[15], LANDMARK_KOORDINATES[17])
    servo[6] = calculate_angle(LANDMARK_KOORDINATES[13], LANDMARK_KOORDINATES[11], LANDMARK_KOORDINATES[23])
    servo[7] = calculate_angle(LANDMARK_KOORDINATES[13], LANDMARK_KOORDINATES[11], LANDMARK_KOORDINATES[15])
    servo[8] = calculate_angle(LANDMARK_KOORDINATES[14], LANDMARK_KOORDINATES[12], LANDMARK_KOORDINATES[24])
    servo[9] = calculate_angle(LANDMARK_KOORDINATES[14], LANDMARK_KOORDINATES[12], LANDMARK_KOORDINATES[16])
    servo[10] = calculate_angle(LANDMARK_KOORDINATES[14], LANDMARK_KOORDINATES[16], LANDMARK_KOORDINATES[18])
    # servo[11] = calculate_angle(LANDMARK_KOORDINATES[13], LANDMARK_KOORDINATES[11], LANDMARK_KOORDINATES[15])
    # servo[12] = calculate_angle(LANDMARK_KOORDINATES[13], LANDMARK_KOORDINATES[11], LANDMARK_KOORDINATES[15])
    # servo[13] = calculate_angle(LANDMARK_KOORDINATES[13], LANDMARK_KOORDINATES[11], LANDMARK_KOORDINATES[15])
    # servo[14] = calculate_angle(LANDMARK_KOORDINATES[13], LANDMARK_KOORDINATES[11], LANDMARK_KOORDINATES[15])
    


    # =================PENGIRIMAN DATA KE ARDUINO========================
    SERVO = [int(val) for val in servo]
    packed_data = struct.pack(format_string, *SERVO)
    if keyboard.is_pressed('s'):
        arduino.write(packed_data)
        print(f"Mengirim: {SERVO} | Ukuran Paket: {len(packed_data)} bytes")
    # print(f"siku kiri : {servo[9]} | siku kanan : {servo[7]} ")
    # =====================================================================
    # Gambar semua landmark pose
    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            image_bgr,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS,
            landmark_drawing_spec=mp_drawing.DrawingSpec(color=(245,117,66), thickness=2, circle_radius=2),
            connection_drawing_spec=mp_drawing.DrawingSpec(color=(245,66,230), thickness=2, circle_radius=2)
        )
    # =====================================================================
    # Tampilkan gambar di jendela yang sudah di-set full screen
    cv2.imshow("MediaPipe Pose", image_bgr)
    frame = np.zeros((550, 350, 3), dtype="uint8")
    frame2 = np.zeros((550, 350, 3), dtype="uint8")
    try :
        cv2.putText(frame2, f"Bahu Kanan : {servo[6]}", (10, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(frame2, f"Siku Kanan : {servo[7]}", (10, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(frame2, f"Pergelangan Kanan : {servo[5]}", (10, 48), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(frame2, f"Bahu Kiri : {servo[8]}", (10, 64), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(frame2, f"Siku Kiri : {servo[9]}", (10, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(frame2, f"Pergelangan Kiri : {servo[10]}", (10, 96), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    except Exception as e:
        print(f"[ERROR] Gagal menampilkan koordinat landmark: {e}")
    for i in range(33):
        nama_landmark = LANDMARK_NAMES[i]
        koordinat_landmark = LANDMARK_KOORDINATES[i]
        cv2.putText(frame, f"{nama_landmark}: {koordinat_landmark}", (10, a), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        a += 16
        if i == 32:
            a = 16
    cv2.imshow("Visualisasi Koordinat Landmark", frame)
    cv2.imshow("Nilai Sudut ", frame2)

    # Keluar jika tombol 'q' ditekan
    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

# Tutup semua
pose.close()
cap.release()
cv2.destroyAllWindows()



def funsi():
    """
██████╗  ██████╗ ██████╗  ██████╗ ████████╗    ████████╗ █████╗ ██████╗ ██╗
██╔══██╗██╔═══██╗██╔══██╗██╔═══██╗╚══██╔══╝    ╚══██╔══╝██╔══██╗██╔══██╗██║
██████╔╝██║   ██║██████╔╝██║   ██║   ██║          ██║   ███████║██████╔╝██║
██╔══██╗██║   ██║██╔══██╗██║   ██║   ██║          ██║   ██╔══██║██╔══██╗██║
██║  ██║╚██████╔╝██████╔╝╚██████╔╝   ██║          ██║   ██║  ██║██║  ██║██║
╚═╝  ╚═╝ ╚═════╝ ╚═════╝  ╚═════╝    ╚═╝          ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝
                                                                           
███████╗ ██████╗ ██████╗     ███████╗██╗   ██╗███╗   ██╗                   
██╔════╝██╔═══██╗██╔══██╗    ██╔════╝██║   ██║████╗  ██║                   
█████╗  ██║   ██║██████╔╝    █████╗  ██║   ██║██╔██╗ ██║                   
██╔══╝  ██║   ██║██╔══██╗    ██╔══╝  ██║   ██║██║╚██╗██║                   
██║     ╚██████╔╝██║  ██║    ██║     ╚██████╔╝██║ ╚████║                   
╚═╝      ╚═════╝ ╚═╝  ╚═╝    ╚═╝      ╚═════╝ ╚═╝  ╚═══╝                   
    """