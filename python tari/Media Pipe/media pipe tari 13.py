import cv2
import mediapipe as mp
import serial
import struct
import numpy as np
import keyboard
import math
import argparse
from collections import deque
import imutils
from imutils.video import VideoStream
import time

# Argument parser
ap = argparse.ArgumentParser()
ap.add_argument("-v", "--video", help="Path to the (optional) video file")
ap.add_argument("-b", "--buffer", default=64, type=int, help="max buffer size")
args = vars(ap.parse_args())
# ============================================================================================
# Inisialisasi MediaPipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=False,
                    model_complexity=1,
                    smooth_landmarks=True,
                    min_detection_confidence=0.5,
                    min_tracking_confidence=0.5)
mp_drawing = mp.solutions.drawing_utils
# ============================================================================================
# --- KONFIGURASI ---
ARDUINO_PORT = 'COM27'
BAUD_RATE = 115200
OPENCM = False
try:
    arduino = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
    OPENCM = True
except serial.SerialException as e:
    OPENCM = False
# ============================================================================================
# Buffer untuk menyimpan titik lintasan bola
pts = deque(maxlen=args["buffer"])
vs = VideoStream(src=0).start()

        #0    1    2  3  4  5  6  7  8    9    10 11 12 13 14 15 
servo = [506, 530, 0, 0, 0, 0, 0, 0, 800, 550, 0, 0, 0, 0, 0, 0]
format_string = '>' + 'h' * 16
game = False
rekam = False
prev_servo_leher_angguk = None # Untuk smoothing pitch (leher angguk)
# ============================================================================================


LANDMARK_NAMES = ["00 HIDUNG", "01 MATA_KIRI_DALAM", "02 MATA_KIRI", "03 MATA_KIRI_LUAR", "04 MATA_KANAN_DALAM",
                  "05 MATA_KANAN", "06 MATA_KANAN_LUAR", "07 TELINGA_KIRI", "08 TELINGA_KANAN", "09 MULUT_KIRI",
                  "10 MULUT_KANAN", "11 BAHU_KIRI", "12 BAHU_KANAN", "13 SIKU_KIRI", "14 SIKU_KANAN",
                  "15 PERGELANGAN_TANGAN_KIRI", "16 PERGELANGAN_TANGAN_KANAN", "17 KELINGKING_KIRI",
                  "18 KELINGKING_KANAN", "19 TELUNJUK_KIRI", "20 TELUNJUK_KANAN", "21 JEMPOL_KIRI", "22 JEMPOL_KANAN",
                  "23 PINGGUL_KIRI", "24 PINGGUL_KANAN", "25 LUTUT_KIRI", "26 LUTUT_KANAN", "27 PERGELANGAN_KAKI_KIRI",
                  "28 PERGELANGAN_KAKI_KANAN", "29 TUMIT_KIRI", "30 TUMIT_KANAN", "31 JARI_TELUNJUK_KAKI_KIRI",
                  "32 JARI_TELUNJUK_KAKI_KANAN"]
LANDMARK_KOORDINATES = [(0, 0, 0)] * 33
new_com = ''
new_com2 = ''


def calculate_angle(a, b, c):
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)
    radians = math.atan2(c[1] - b[1], c[0] - b[0]) - math.atan2(a[1] - b[1], a[0] - b[0])
    angle = abs(radians * 180.0 / math.pi)
    if angle > 180.0:
        angle = 360 - angle
    return angle


while True:
    frame = vs.read()
    frame = frame[1] if args.get("video", False) else frame
    if frame is None:
        break
    WEBCAM_HEIGHT, WEBCAM_WIDTH, _ = frame.shape
    frame = imutils.resize(frame, width=WEBCAM_WIDTH, height=WEBCAM_HEIGHT) 
    image_frame_flipped = cv2.flip(frame, 1)
    image_rgb = cv2.cvtColor(image_frame_flipped, cv2.COLOR_BGR2RGB)

    results = pose.process(image_rgb)

    image_bgr = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)
    image_height, image_width, _ = image_bgr.shape

    # --- PERHITUNGAN KOORDINAT X DAN Y ---
    if results.pose_landmarks:
        try:
            landmarks = results.pose_landmarks.landmark
            
            # Loop ini HANYA untuk mengisi LANDMARK_KOORDINATES
            for i in range(33):
                koordinat_landmark = landmarks[i]
                LANDMARK_KOORDINATES[i] = (
                int(koordinat_landmark.x * image_width), int(image_height * (1 - koordinat_landmark.y)),
                int(10 * koordinat_landmark.z))
                if LANDMARK_KOORDINATES[i][0] < 0 or LANDMARK_KOORDINATES[i][1] < 0:
                    LANDMARK_KOORDINATES[i] = (0, 0, 0)
            
            # --- PERBAIKAN 1: Blok ini (sampai servo[1]) dipindahkan ke LUAR loop 'for i in range(33)' ---
            # Sekarang blok ini ada di indentasi yang benar.

            # --- PERHITUNGAN BARU: PUTARAN LEHER ---
            # 1. Ambil landmark untuk bahu, dan hidung/mulut
            l_shoulder_lm = landmarks[11]  # LEFT_SHOULDER
            r_shoulder_lm = landmarks[12]  # RIGHT_SHOULDER
            nose_lm = landmarks[0]  # NOSE

            # 2. Hitung titik tengah antara kedua bahu sebagai referensi torso
            shoulder_mid_x = (l_shoulder_lm.x + r_shoulder_lm.x) / 2
            shoulder_mid_y = (l_shoulder_lm.y + r_shoulder_lm.y) / 2

            # --- YAW (putar kiri/kanan) ---
            horizontal_diff = nose_lm.x - shoulder_mid_x
            raw_min = -0.15
            raw_max = 0.15
            servo_leher = np.interp(horizontal_diff, [raw_min, raw_max], [180, 0])
            servo_leher = int(np.clip(servo_leher, 0, 180))

            # --- PITCH (angguk) ---
            mouth_l_lm = landmarks[9]  # MOUTH_LEFT
            mouth_r_lm = landmarks[10]  # MOUTH_RIGHT
            mouth_mid_y = (mouth_l_lm.y + mouth_r_lm.y) / 2

            # --- PERBAIKAN 2: Logika vertical_diff dibalik agar nilainya POSITIF ---
            # shoulder_mid_y (misal 0.3) - mouth_mid_y (misal 0.2) = 0.1 (POSITIF)
            # Saat menunduk: mouth_mid_y membesar (misal 0.25), diff = 0.3 - 0.25 = 0.05 (jarak mengecil)
            # Saat terangkat: mouth_mid_y mengecil (misal 0.15), diff = 0.3 - 0.15 = 0.15 (jarak membesar)
            vertical_diff = shoulder_mid_y - mouth_mid_y

            # --- PERBAIKAN 3: (PENTING UNTUK DEBUGGING) ---
            # Aktifkan print di bawah ini untuk melihat nilai 'vertical_diff' di console
            # Ini akan membantu Anda menentukan rentang 'raw_min_angguk' dan 'raw_max_angguk'
            print(f"DEBUG: vertical_diff = {vertical_diff:.4f}")

            # Rentang contoh — SESUAIKAN SETELAH MELIHAT HASIL DEBUG:
            # Kita petakan:
            # Jarak besar (terangkat) -> 0
            # Jarak kecil (menunduk) -> 180
            raw_min_angguk = 0.05  # posisi paling menunduk (jarak kecil)
            raw_max_angguk = 0.15  # posisi paling terangkat (jarak besar)

            # Map ke sudut servo: [min, max] -> [180, 0] (dibalik)
            servo_leher_angguk_raw = np.interp(vertical_diff, [raw_min_angguk, raw_max_angguk], [180, 0])
            servo_leher_angguk = int(np.clip(servo_leher_angguk_raw, 0, 180))

            # --- Smoothing (EMA) untuk mengurangi jitter ---
            try:
                alpha = 0.45
                if prev_servo_leher_angguk is None:
                    smoothed = servo_leher_angguk
                else:
                    smoothed = int(prev_servo_leher_angguk * (1 - alpha) + servo_leher_angguk * alpha)
                prev_servo_leher_angguk = smoothed
                servo_leher_angguk = smoothed
            except NameError:
                prev_servo_leher_angguk = servo_leher_angguk

            # Tulis ke array servo
            servo[0] = servo_leher
            servo[1] = servo_leher_angguk


        except Exception as e:
            # print(f"Error: {e}") # Aktifkan untuk debugging jika perlu
            pass  # Lewati jika ada landmark yang tidak terlihat

    # [ ... sisa kode servo[5] s/d servo[10] yang di-comment tetap sama ... ]

    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            image_bgr,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS,
            landmark_drawing_spec=mp_drawing.DrawingSpec(color=(245, 117, 66), thickness=2, circle_radius=2),
            connection_drawing_spec=mp_drawing.DrawingSpec(color=(245, 66, 230), thickness=2, circle_radius=2)
        )
    # =====================================================================

    canvas = np.zeros((image_height + 100, image_width + 560, 3), dtype=np.uint8)
    y1 = 10
    y2 = 10 + image_bgr.shape[0] 
    x1 = 550
    x2 = 550 + image_bgr.shape[1] 
    y2 = min(y2, image_height + 100)
    x2 = min(x2, image_width + 550)
    image_bgr = image_bgr[0: (y2 - y1), 0: (x2 - x1)]
    cv2.putText(canvas, "       RATARO GAMES (^_^)        ", (700, image_height + 40), cv2.FONT_HERSHEY_SIMPLEX,0.4, (255, 255, 255), 1)
    cv2.putText(canvas, "Oleh Divisi IRIS, ROBOTEHC TADULAKO 2025", (700, image_height + 56), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)

    try:
        cv2.putText(canvas, f"Bahu Kanan : {servo[6]}", (350, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(canvas, f"Siku Kanan : {servo[7]}", (350, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(canvas, f"Pergelangan Kanan : {servo[5]}", (350, 48), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255),1)
        cv2.putText(canvas, f"Bahu Kiri : {servo[8]}", (350, 64), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(canvas, f"Siku Kiri : {servo[9]}", (350, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(canvas, f"Pergelangan Kiri : {servo[10]}",(350, 96), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255),1)
        cv2.putText(canvas, f"Leher Angguk : {servo[1]}", (350, 112), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(canvas, f"Leher Putar : {servo[0]}", (350, 128), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(canvas, f"OpenCM Status : ", (350, image_height - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(255, 255, 255), 1)
        
    except Exception as e:
        cv2.putText(canvas, f"[ERROR] ada yang salah: {e}",(10, image_height + 81), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)

    # =================OPENCM CONFIGUEATION===============================================
    key = cv2.waitKey(1) & 0xFF
    if not OPENCM:
        cv2.putText(canvas, f"{OPENCM}", (470, image_height - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)
        cv2.putText(canvas, f"Hubungkan OPENCM dan", (350, image_height - 10 + 16), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 0, 255), 1)
        cv2.putText(canvas, f"Masukkan COM Kemudian Enter ", (350, image_height - 10 + 32), cv2.FONT_HERSHEY_SIMPLEX,0.4, (0, 0, 255), 1)
        if key == 8:  # ASCII untuk Backspace
            new_com = new_com[:-1]
        elif key == 13:  # ASCII untuk Enter
            if new_com == "quit":break
            else:
                try:
                    arduino = serial.Serial(new_com, BAUD_RATE, timeout=1)
                    OPENCM = True
                    new_com2 = new_com
                    new_com = ''
                except serial.SerialException as e:
                    ARDUINO_PORT = new_com
                    new_com = ''
        elif 32 <= key <= 126: # Karakter yang bisa dicetak
            new_com += chr(key)
        cv2.putText(canvas, f"Masukkan COM : {new_com}", (350, image_height - 10 + 48), cv2.FONT_HERSHEY_SIMPLEX,0.4, (0, 255, 255), 1)
        cv2.putText(canvas, f"Gagal Terhubung Ke {ARDUINO_PORT}", (350, image_height - 10 + 64), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 0, 255), 1)
    else:
        cv2.putText(canvas, f"'L' Untuk kunci", (350, image_height - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(255, 255, 255), 1)
        cv2.putText(canvas, f"{OPENCM}", (470, image_height - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)
        cv2.putText(canvas, f"Tekan dan Tahan S", (350, image_height - 10 + 16), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 255, 255), 1)
        cv2.putText(canvas, f"Untuk Mengirim Data", (350, image_height - 10 + 32), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 255, 255), 1)
        cv2.putText(canvas, f"Ke {new_com2}", (350, image_height - 10 + 48), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 255, 255), 1)
    # ==============================================================================
    
    # --- PERBAIKAN 4: Reset 'a' di dalam while loop, SEBELUM for loop print ---
    a = 15 # Variabel 'a' di-reset di sini setiap frame
    
    # Print land mark
    for i in range(33):
        nama_landmark = LANDMARK_NAMES[i]
        koordinat_landmark = LANDMARK_KOORDINATES[i]
        cv2.putText(canvas, f"{nama_landmark}: {koordinat_landmark}", (10, a), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(255, 255, 255), 1)
        a += 16
        # Baris 'if i == 32: a = 16' dihapus karena sudah di-reset di luar loop
        
    # =================PENGIRIMAN DATA KE ARDUINO========================
    SERVO = [int(val) for val in servo]
    packed_data = struct.pack(format_string, *SERVO)
    
    # Logika 'L' key press (toggle)
    if key == ord('l') and OPENCM:
        rekam = not rekam # Membalik status rekam
        time.sleep(0.2) # Kasih jeda sedikit biar tidak mental-mentul
        
    if rekam:
        cv2.putText(canvas, f"Terbuka", (470, image_height - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 255, 255), 1)
        try:
            arduino.write(packed_data)
            cv2.putText(canvas, f"Berhasil Mengirim: {SERVO} | Ukuran Paket: {len(packed_data)} bytes", (10, image_height + 65), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 255, 255), 1)
        except Exception as e:
            cv2.putText(canvas, f"Gagal Mengirim: {SERVO} | Eror = {e}",(10, image_height + 65), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)
            OPENCM = False
    if not rekam:
        cv2.putText(canvas, f"Terkunci", (470, image_height - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 0, 255), 1)

    # Logika 'S' key press (tahan)
    if keyboard.is_pressed('s') and OPENCM:
        try:
            arduino.write(packed_data)
            cv2.putText(canvas, f"Berhasil Mengirim: {SERVO} | Ukuran Paket: {len(packed_data)} bytes", (10, image_height + 65), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 255, 255), 1)
        except Exception as e:
            cv2.putText(canvas, f"Gagal Mengirim: {SERVO} | Eror = {e}",(10, image_height + 65), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)
            OPENCM = False

    # =====================================================================
    canvas[y1:y2, x1:x2] = image_bgr
    cv2.putText(canvas, "TTD Ketua Divisi IRIS", (562, 23), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 0),1)
    cv2.putText(canvas, "~Qhiran", (562, 42), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 0),1)
    cv2.imshow("Rataro Games     |    Klik 'q' atau ketik 'quit' Untuk Keluar", canvas)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Tutup semua
pose.close()
vs.stop()
if OPENCM:
    arduino.close()
cv2.destroyAllWindows()