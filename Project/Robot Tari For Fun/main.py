import sys
import cv2
import mediapipe as mp
import serial
import struct
import numpy as np
import keyboard
import tampilan1
from tampilan1 import welcome, welcome2
from proses1 import calculate_angle
import argparse
from collections import deque
import imutils
from imutils.video import VideoStream
import pygame
from drawing import draw_text
import os


def resource_path(relative_path):
    """ Mendapatkan path absolut ke sumber daya, bekerja untuk dev dan untuk PyInstaller """
    try:
        # PyInstaller membuat folder temp dan menyimpan path di _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)
font_path = resource_path("consola.ttf")

# Inisialisasi pygame
pygame.init()
screen = pygame.display.set_mode((840, 420)) # Ukuran screen disesuaikan
pygame.display.set_caption("Robot Tari Games      | Tekan 'Q' atau 'q' Untuk Keluar")

FONT_BESAR = pygame.font.Font(font_path, 17)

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


servo = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
format_string = '>' + 'h' * 16
game = False

welcome2(screen)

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

b = True

LANDMARK_KOORDINATES = [(0, 0, 0)] * 33
new_com = ''
new_com2 = ''

while True:
    frame = vs.read()
    frame = frame[1] if args.get("video", False) else frame
    if frame is None:
        break
    WEBCAM_HEIGHT, WEBCAM_WIDTH, _ = frame.shape
    frame = imutils.resize(frame, width=WEBCAM_WIDTH, height=WEBCAM_HEIGHT)  # Contoh dengan height = 600
    # Balik gambar dan konversi warna
    image_frame_flipped = cv2.flip(frame, 1)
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
                LANDMARK_KOORDINATES[i] = (
                int(koordinat_landmark.x * image_width), int(image_height * (1 - koordinat_landmark.y)),
                int(10 * koordinat_landmark.z))
                if LANDMARK_KOORDINATES[i][0] < 0 or LANDMARK_KOORDINATES[i][1] < 0:
                    LANDMARK_KOORDINATES[i] = (0, 0, 0)

            # --- PERHITUNGAN BARU: PUTARAN LEHER ---
            # 1. Ambil landmark untuk bahu, dan hidung
            l_shoulder_lm = landmarks[11]  # LEFT_SHOULDER
            r_shoulder_lm = landmarks[12]  # RIGHT_SHOULDER
            nose_lm = landmarks[0]  # NOSE

            # 2. Hitung titik tengah antara kedua bahu sebagai referensi torso
            shoulder_mid_x = (l_shoulder_lm.x + r_shoulder_lm.x) / 2

            # 3. Hitung perbedaan horizontal antara hidung dan tengah bahu
            # Ini memberikan indikasi seberapa jauh kepala berputar ke kiri atau kanan
            horizontal_diff = nose_lm.x - shoulder_mid_x

            raw_min = -0.15  # Perkiraan untuk melihat full ke kanan
            raw_max = 0.15  # Perkiraan untuk melihat full ke kiri

            # Menggunakan np.interp untuk pemetaan yang lebih bersih dan aman
            servo_leher = np.interp(horizontal_diff, [raw_min, raw_max], [180, 0])
            servo_leher = int(np.clip(servo_leher, 0, 180))

            mouth_l_lm = landmarks[9]  # MOUTH_LEFT
            mouth_r_lm = landmarks[10]  # MOUTH_RIGHT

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
            pass  # Lewati jika ada landmark yang tidak terlihat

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
    # Gambar semua landmark pose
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
    y2 = 10 + image_bgr.shape[0]  # Tinggi frame setelah resize
    x1 = 550
    x2 = 550 + image_bgr.shape[1]  # Lebar frame setelah resize
    y2 = min(y2, image_height + 100)
    x2 = min(x2, image_width + 550)
    image_bgr = image_bgr[0: (y2 - y1), 0: (x2 - x1)]

    cv2.putText(canvas, "ROBOT TARI GAMES (^_^)", (750, image_height + 40), cv2.FONT_HERSHEY_SIMPLEX,0.4, (255, 255, 255), 1)
    cv2.putText(canvas, "Oleh Divisi IRIS, ROBOTEHC TADULAKO 2025", (700, image_height + 56), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    cv2.putText(canvas, "TTD Ketua Divisi IRIS     ~Qhiran", (760, image_height + 72), cv2.FONT_HERSHEY_SIMPLEX,0.4, (255, 255, 255), 1)
        # b = False

    try:
        cv2.putText(canvas, f"Bahu Kanan : {servo[6]}", (350, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(canvas, f"Siku Kanan : {servo[7]}", (350, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(canvas, f"Pergelangan Kanan : {servo[5]}", (350, 48), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255),1)
        cv2.putText(canvas, f"Bahu Kiri : {servo[8]}", (350, 64), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(canvas, f"Siku Kiri : {servo[9]}", (350, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(canvas, f"Pergelangan Kiri : {servo[10]}",(350, 96), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255),1)
        cv2.putText(canvas, f"OpenCM Status : ", (350, image_height - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(255, 255, 255), 1)
        if not OPENCM:
            cv2.putText(canvas, f"{OPENCM}", (470, image_height - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 0, 255), 1)
            cv2.putText(canvas, f"Hubungkan OPENCM dan", (350, image_height - 10 + 16), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 0, 255), 1)
            cv2.putText(canvas, f"Masukkan COM Kemudian Enter ", (350, image_height - 10 + 32), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)
            cv2.putText(canvas, "Masukkan COM : ", (350, image_height - 10 + 48), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 0),1)  # Contoh warna kuning
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:  # Tombol Enter
                        try:
                            arduino = serial.Serial(new_com, BAUD_RATE, timeout=1)
                            OPENCM = True
                            new_com2 = new_com
                            new_com = ''
                        except serial.SerialException as e:
                            new_com = ''
                    elif event.key == pygame.K_BACKSPACE:
                        tebakan_user = tebakan_user[:-1]
                    else:
                        new_com += event.unicode
        else:
            cv2.putText(canvas, f"{OPENCM}", (470, image_height - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 255, 255), 1)
            cv2.putText(canvas, f"Tekan dan Tahan S", (350, image_height - 10 + 16), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 255, 255), 1)
            cv2.putText(canvas, f"Untuk Mengirim Data", (350, image_height - 10 + 32),cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)
            cv2.putText(canvas, f"Ke {new_com2}", (350, image_height - 10 + 48), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 255, 255), 1)

    except Exception as e:
        cv2.putText(canvas, f"[ERROR] ada yang salah: {e}",(10, image_height + 81), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)

    if keyboard.is_pressed('s'):
        try:
            arduino.write(packed_data)
            cv2.putText(canvas, f"Berhasil Mengirim: {SERVO} | Ukuran Paket: {len(packed_data)} bytes", (10, image_height + 65), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(0, 255, 255), 1)
        except:
            OPENCM = False
            cv2.putText(canvas, f"Gagal Mengirim: {SERVO} | Ukuran Paket: {len(packed_data)} bytes",(10, image_height + 65), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)
    for i in range(33):
        nama_landmark = tampilan1.LANDMARK_NAMES[i]
        koordinat_landmark = LANDMARK_KOORDINATES[i]
        cv2.putText(canvas, f"{nama_landmark}: {koordinat_landmark}", (10, a), cv2.FONT_HERSHEY_SIMPLEX, 0.4,(255, 255, 255), 1)
        a += 16
        if i == 32:
            a = 16
    canvas[y1:y2, x1:x2] = image_bgr

    if not game:
        screen = pygame.display.set_mode((image_width + 560, image_height + 100))
        game = True

    image_pygame = cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB)
    frame_surface = pygame.surfarray.make_surface(image_pygame)
    frame_surface = pygame.transform.rotate(frame_surface, -90)  # Rotasi karena orientasi array
    frame_surface = pygame.transform.flip(frame_surface, True, False)  # Flip horizontal
    screen.blit(frame_surface, (0, 0))  # Tampilkan di posisi (0,0)



    # Tampilkan surface di jendela Pygame
    if not OPENCM:
        draw_text(screen, new_com, FONT_BESAR, (255, 255, 255), 480, image_height + 34)
    else :
        draw_text(screen, "", FONT_BESAR, (0, 0, 0), 470, image_height + 29)


    # =================PENGIRIMAN DATA KE ARDUINO========================
    SERVO = [int(val) for val in servo]
    packed_data = struct.pack(format_string, *SERVO)
    if keyboard.is_pressed('Q'):
        sys.exit()
    # print(f"siku kiri : {servo[9]} | siku kanan : {servo[7]} ")
    # =====================================================================
    pygame.display.flip()

# Tutup semua
pose.close()
vs.release()
cv2.destroyAllWindows()