import cv2
import mediapipe as mp
import serial
import struct
import time
import numpy as np
import math
import keyboard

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
    arduino = None

# Buka webcam
cap = cv2.VideoCapture(0)

# Inisialisasi semua servo di posisi tengah (90 derajat)
servo = [90] * 16
format_string = '>' + 'h' * 16

def calculate_angle_xy(a, b, c):
    """
    Menghitung sudut pada bidang XY (tampak depan).
    Inputnya adalah objek landmark langsung (memiliki .x, .y, .z).
    """
    # Mengonversi input ke array numpy
    a = np.array([a.x, a.y]) # Hanya gunakan X dan Y
    b = np.array([b.x, b.y])
    c = np.array([c.x, c.y])

    # Hitung sudut menggunakan atan2
    radians = math.atan2(c[1] - b[1], c[0] - b[0]) - math.atan2(a[1] - b[1], a[0] - b[0])
    angle = abs(radians * 180.0 / math.pi)

    if angle > 180.0:
        angle = 360 - angle
    return angle

def calculate_angle_yz(a, b, c):
    """
    FUNGSI BARU: Menghitung sudut pada bidang YZ (tampak samping).
    Ini untuk mendeteksi gerakan maju-mundur.
    Inputnya adalah objek landmark langsung (memiliki .x, .y, .z).
    """
    # Mengonversi input ke array numpy
    a = np.array([a.y, a.z]) # Hanya gunakan Y dan Z
    b = np.array([b.y, b.z])
    c = np.array([c.y, c.z])

    # Hitung sudut menggunakan atan2
    radians = math.atan2(c[1] - b[1], c[0] - b[0]) - math.atan2(a[1] - b[1], a[0] - b[0])
    angle = abs(radians * 180.0 / math.pi)

    if angle > 180.0:
        angle = 360 - angle
    return angle

# === Indeks Landmark (untuk kejelasan kode) ===
NOSE = 0
LEFT_SHOULDER = 11
RIGHT_SHOULDER = 12
LEFT_ELBOW = 13
RIGHT_ELBOW = 14
LEFT_WRIST = 15
RIGHT_WRIST = 16
LEFT_HIP = 23
RIGHT_HIP = 24

while cap.isOpened():
    success, image_frame = cap.read()
    if not success:
        print("Tidak dapat membaca dari webcam.")
        break

    image_frame_flipped = cv2.flip(image_frame, 1)
    image_rgb = cv2.cvtColor(image_frame_flipped, cv2.COLOR_BGR2RGB)
    results = pose.process(image_rgb)
    image_bgr = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)

    if results.pose_landmarks:
        # Gunakan 'landmarks' langsung yang berisi data x, y, dan z
        landmarks = results.pose_landmarks.landmark
        
        try:
            # === PERHITUNGAN SUDUT ===
            
            # 1. Leher (Logika Anda sudah bagus, kita pertahankan)
            # ... (kode leher bisa ditambahkan kembali di sini jika perlu) ...
            
            # 2. Lengan Kanan
            shoulder_r = landmarks[RIGHT_SHOULDER]
            elbow_r = landmarks[RIGHT_ELBOW]
            wrist_r = landmarks[RIGHT_WRIST]
            hip_r = landmarks[RIGHT_HIP]
            
            # Sudut Siku Kanan (XY Plane)
            angle_siku_kanan = calculate_angle_xy(shoulder_r, elbow_r, wrist_r)
            # Kalibrasi: Lengan lurus ~180, tertekuk ~30. Sesuaikan!
            servo[7] = np.interp(angle_siku_kanan, [30, 170], [180, 0])

            # Sudut Bahu Kanan NAIK-TURUN (XY Plane)
            angle_bahu_kanan_xy = calculate_angle_xy(hip_r, shoulder_r, elbow_r)
            # Kalibrasi: Lengan di samping ~20, diangkat ~90. Sesuaikan!
            servo[6] = np.interp(angle_bahu_kanan_xy, [20, 90], [0, 180])

            # Sudut Bahu Kanan MAJU-MUNDUR (YZ Plane) - INI YANG BARU
            angle_bahu_kanan_yz = calculate_angle_yz(hip_r, shoulder_r, elbow_r)
            # Kalibrasi: Lengan ke depan ~90, ke belakang ~20. Sesuaikan!
            servo[2] = np.interp(angle_bahu_kanan_yz, [20, 90], [180, 0])

            # 3. Lengan Kiri
            shoulder_l = landmarks[LEFT_SHOULDER]
            elbow_l = landmarks[LEFT_ELBOW]
            wrist_l = landmarks[LEFT_WRIST]
            hip_l = landmarks[LEFT_HIP]

            # Sudut Siku Kiri (XY Plane)
            angle_siku_kiri = calculate_angle_xy(shoulder_l, elbow_l, wrist_l)
            servo[9] = np.interp(angle_siku_kiri, [30, 170], [0, 180])

            # Sudut Bahu Kiri NAIK-TURUN (XY Plane)
            angle_bahu_kiri_xy = calculate_angle_xy(hip_l, shoulder_l, elbow_l)
            servo[8] = np.interp(angle_bahu_kiri_xy, [20, 90], [180, 0])

            # Sudut Bahu Kiri MAJU-MUNDUR (YZ Plane) - INI YANG BARU
            angle_bahu_kiri_yz = calculate_angle_yz(hip_l, shoulder_l, elbow_l)
            servo[3] = np.interp(angle_bahu_kiri_yz, [20, 90], [0, 180])
            
            # Membersihkan nilai servo agar tetap dalam rentang 0-180
            for i in range(len(servo)):
                servo[i] = int(np.clip(servo[i], 0, 180))

        except Exception as e:
            # print(f"Error: {e}") # Aktifkan untuk debug jika perlu
            pass

    # =================PENGIRIMAN DATA KE ARDUINO========================
    packed_data = struct.pack(format_string, *servo)
    if keyboard.is_pressed('s') and arduino:
        arduino.write(packed_data)
        print(f"Mengirim: {servo}")
    
    # Tampilkan info untuk debug
    print(f"Bahu Kanan(XY): {int(servo[6])} | Bahu Kanan(YZ): {int(servo[2])} || Bahu Kiri(XY): {int(servo[8])} | Bahu Kiri(YZ): {int(servo[3])}")

    # =====================================================================
    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            image_bgr, results.pose_landmarks, mp_pose.POSE_CONNECTIONS,
            landmark_drawing_spec=mp_drawing.DrawingSpec(color=(245, 117, 66), thickness=2, circle_radius=2),
            connection_drawing_spec=mp_drawing.DrawingSpec(color=(245, 66, 230), thickness=2, circle_radius=2)
        )
    cv2.imshow("MediaPipe Pose", image_bgr)

    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

# Tutup semua
pose.close()
cap.release()
cv2.destroyAllWindows()
if arduino:
    arduino.close()