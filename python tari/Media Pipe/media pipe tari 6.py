import cv2
import mediapipe as mp
import serial
import struct
import time
import numpy as np
import math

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
try:
    print(f"Mencoba terhubung ke {ARDUINO_PORT}...")
    arduino = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)
    print("Terhubung. Mulai mengirim data...")
except serial.SerialException as e:
    print(f"[ERROR] Gagal membuka port serial: {e}")
except KeyboardInterrupt:
    print("\nProgram dihentikan.")



# Buka webcam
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



# Indeks landmark yang akan digunakan
# Indeks Landmark MediaPipe Pose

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
a = 15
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

LANDMARK_KOORDINATES = [
     (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), 
                        (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), 
                        (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), 
                        (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)]


shoulder_coords = (0, 0)
elbow_coords = (0, 0)
wrist_coords = (0, 0)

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

            # 1. Ambil landmark untuk bahu, siku, dan pergelangan tangan kanan
            Left_shoulder = landmarks[LEFT_SHOULDER]
            Left_elbow = landmarks[LEFT_ELBOW]
            Left_wrist = landmarks[LEFT_WRIST]

            # 2. Hitung koordinat piksel untuk setiap titik


            Left_shoulder_coords = (int(Left_shoulder.x * image_width), int(image_height * (1 - Left_shoulder.y)))
            Left_elbow_coords = (int(Left_elbow.x * image_width), int(image_height * (1 - Left_elbow.y)))
            Left_wrist_coords = (int(Left_wrist.x * image_width), int(image_height * (1 - Left_wrist.y)))
            LANDMARK_KOORDINATES [11] = Left_shoulder_coords
            LANDMARK_KOORDINATES [13] = Left_elbow_coords
            LANDMARK_KOORDINATES [15] = Left_wrist_coords
            

            # --- PERHITUNGAN BARU: PUTARAN LEHER ---
            # 1. Ambil landmark untuk bahu, dan hidung
            l_shoulder_lm = landmarks[LEFT_SHOULDER]
            r_shoulder_lm = landmarks[RIGHT_SHOULDER]
            nose_lm = landmarks[NOSE]

            # 2. Hitung titik tengah antara kedua bahu sebagai referensi torso
            shoulder_mid_x = (l_shoulder_lm.x + r_shoulder_lm.x) / 2

            # 3. Hitung perbedaan horizontal antara hidung dan tengah bahu
            # Ini memberikan indikasi seberapa jauh kepala berputar ke kiri atau kanan
            horizontal_diff = nose_lm.x - shoulder_mid_x

            # 4. Petakan perbedaan ini ke rentang sudut servo (0-180)
            # Nilai -0.15 dan 0.15 adalah rentang perkiraan untuk putaran penuh ke kiri/kanan.
            # Anda mungkin perlu menyesuaikan nilai ini agar sesuai dengan kondisi Anda.
            raw_min = -0.15  # Perkiraan untuk melihat full ke kanan
            raw_max = 0.15   # Perkiraan untuk melihat full ke kiri
            
            # Menggunakan np.interp untuk pemetaan yang lebih bersih dan aman
            servo_leher = np.interp(horizontal_diff, [raw_min, raw_max], [180, 0])

            # Batasi nilai servo antara 0 dan 180 untuk keamanan
            servo_leher = int(np.clip(servo_leher, 0, 180))
            
            # Tampilkan nilai servo leher di layar

            mouth_l_lm = landmarks[MOUTH_LEFT]
            mouth_r_lm = landmarks[MOUTH_RIGHT]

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
            Left_elbow_coords = (0, 0)  # Reset koordinat siku jika terjadi kesalahan
            pass # Lewati jika ada landmark yang tidak terlihat
    
    servo[6] = Left_elbow_coords [1]
    servo[7] = calculate_angle(Left_elbow_coords, Left_shoulder_coords, Left_wrist_coords)
    

    SERVO = [int(val) for val in servo]
    packed_data = struct.pack(format_string, *SERVO)
    arduino.write(packed_data)
    print(f"Mengirim: {SERVO} | Ukuran Paket: {len(packed_data)} bytes")
        
    # Gambar semua landmark pose
    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            image_bgr,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS,
            landmark_drawing_spec=mp_drawing.DrawingSpec(color=(245,117,66), thickness=2, circle_radius=2),
            connection_drawing_spec=mp_drawing.DrawingSpec(color=(245,66,230), thickness=2, circle_radius=2)
        )

    # Tampilkan gambar di jendela yang sudah di-set full screen
    cv2.imshow("MediaPipe Pose", image_bgr)
    frame = np.zeros((500, 350, 3), dtype="uint8")
    for i in range(33):
                nama_landmark = LANDMARK_NAMES[i]
                koordinat_landmark = LANDMARK_KOORDINATES[i]
                teks = f"{nama_landmark}: ({koordinat_landmark})"
                cv2.putText(frame, teks, (10, a), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
                a += 16
                if i == 32:
                    a = 16
    cv2.imshow("Visualisasi Koordinat Landmark", frame)

    # Keluar jika tombol 'q' ditekan
    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

# Tutup semua
pose.close()
cap.release()
cv2.destroyAllWindows()