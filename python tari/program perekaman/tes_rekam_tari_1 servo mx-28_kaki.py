import serial
import os
import keyboard as kb
import time
import cv2 as c
import numpy as np

# --- Penyesuaian ---
# Arduino mengirim 11 data servo (ID 5 s/d 15)
JUMLAH_SERVO = 12
servo = [0] * JUMLAH_SERVO  # List untuk 11 nilai servo
temp = [0] * JUMLAH_SERVO   # List untuk 11 nilai temp

NANO_PORT = 'COM21'  # Sesuaikan dengan port Arduino Anda

try:
    print(f"Mencoba terhubung ke {NANO_PORT}...")
    ser_nano = serial.Serial(NANO_PORT, 9600, timeout=1)
    print("Terhubung. Menunggu data...")

except serial.SerialException as e:
    print(f"[FATAL] Gagal terhubung ke port serial: {e}")
    exit() # Keluar jika gagal terhubung

os.system("cls")

def hapus():
    os.system("cls")
    print("Program untuk membaca derajat servo dari OpenCM")
    print("Pastikan OpenCM sudah di-upload dengan kode yang sesuai (11 servo)")
    print("Tekan 'z' untuk menampilkan/menghentikan derajat servo di terminal")
    print("Tekan 'delete' untuk membersihkan layar")
    print("Tekan 'q' pada jendela OpenCV untuk keluar")

# --- Penyesuaian ---
# Fungsi diperbarui untuk menampilkan 11 servo
def instruksi_cv(canvas, servo_data):
    c.putText(canvas, "Program untuk membaca derajat servo dari OpenCM (11 Servo)",(20, 20), c.FONT_HERSHEY_SIMPLEX,0.4, (255, 255, 255), 1)
    c.putText(canvas, "Pastikan OpenCM sudah di-upload dengan kode yang sesuai",(20, 40), c.FONT_HERSHEY_SIMPLEX,0.4, (255, 255, 255), 1)
    c.putText(canvas, "Tekan 'z' untuk rekam/stop, 'delete' untuk clear, 'q' untuk keluar",(20, 60), c.FONT_HERSHEY_SIMPLEX,0.4, (255, 255, 255), 1)

    # Menampilkan ID Servo sesuai kode Arduino
    id_servo_str = "ID:       5      6     7     8    9    10   11   12    13    14    15    16"

    id_servo_kaki_kanan = "Kaki Kanan  :    5     7    9    11    13    15"
    id_servo_kaki_kiri =  "Kaki Kiri     :    6     8    10   12    14    16"

    
    
    c.putText(canvas, id_servo_str, (20, 100), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)

    # Menampilkan nilai derajat
    if len(servo_data) == JUMLAH_SERVO:
        servo_data_kanan = [servo_data[i] for i in range(0, JUMLAH_SERVO, 2)]  # ID ganjil
        servo_data_kiri = [servo_data[i] for i in range(1, JUMLAH_SERVO, 2)]   # ID genap
        
        derajat_str_kanan = "Kaki Kanan  : " + " ".join([f"{s: <4}" for s in servo_data_kanan])
        derajat_str_kiri =  "Kaki Kiri     : " + " ".join([f"{s: <4}" for s in servo_data_kiri])
        # Format string agar lurus secara vertikal
        derajat_str = "Derajat: " + " ".join([f"{s: <4}" for s in servo_data])
    else:
        derajat_str = "Menunggu data..."
        
    c.putText(canvas, derajat_str, (20, 120), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    c.putText(canvas, id_servo_kaki_kanan, (20, 160), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    c.putText(canvas, derajat_str_kanan, (20, 180), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    c.putText(canvas, id_servo_kaki_kiri, (20, 220), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    c.putText(canvas, derajat_str_kiri, (20, 240), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)

    
    # Teks "Kaki" yang lama dihapus karena tidak lagi relevan dengan 11 servo


rekam = False
z_pressed_sebelumnya = False # Variabel untuk state tombol 'z'

hapus() # Tampilkan instruksi awal

while True:
    line = ""
    try:
        line = ser_nano.readline().decode('utf-8')
    except Exception as e:
        print(f"Error membaca serial: {e}")
        time.sleep(0.1)
        continue
        
    parts = line.strip().split(',')
    canvas = np.zeros((400, 860, 3), dtype=np.uint8) # Canvas bisa dikecilkan
    
    # --- Penyesuaian ---
    # Kode Arduino mengirim 11 nilai + 1 koma di akhir, jadi total 12 'parts' (part terakhir kosong)
    if len(parts) == 13: 
        try:
            for i in range(JUMLAH_SERVO): # Ambil 11 data pertama
                servo[i] = int(parts[i])
            
            # Logika 'rekam' (merekam perubahan)
            if rekam:
                # Cek apakah ada perubahan signifikan
                perubahan_terdeteksi = False
                for i in range(JUMLAH_SERVO):
                    if (servo[i] >= temp[i] + 3) or (servo[i] <= temp[i] - 3):
                        perubahan_terdeteksi = True
                        break # Cukup satu perubahan
                
                if perubahan_terdeteksi:
                    print("ID:       5      6     7     8    9    10   11   12    13    14    15    16")
                    derajat_str_terminal = ", ".join([f"{s: <4}" for s in servo])
                    print("Derajat: {" f"{derajat_str_terminal}""}")
                    temp = servo.copy()
                    
        except ValueError:
            # Ini bisa terjadi jika data tidak lengkap atau rusak
            # print(f"Data tidak valid diterima: {parts}") 
            pass # Abaikan saja data yang rusak
        except Exception as e:
            print(f"Error parsing data: {e}")

    # Panggil fungsi cv yang sudah diperbarui
    instruksi_cv(canvas, servo)

    # --- Penyesuaian ---
    # Logika toggle 'z' yang lebih stabil (mendeteksi 1x tekan)
    z_sedang_ditekan = kb.is_pressed('z')
    if z_sedang_ditekan and not z_pressed_sebelumnya:
        # Tombol 'z' baru saja ditekan (rising edge)
        rekam = not rekam # Toggle (membalik nilai True/False)
        if rekam:
            print("\n--- Rekam DIMULAI ---")
            # Saat mulai rekam, samakan temp dengan servo agar tidak langsung print
            temp = servo.copy() 
        else:
            print("--- Rekam DIHENTIKAN ---\n")
    z_pressed_sebelumnya = z_sedang_ditekan # Simpan state tombol z
    
    
    if kb.is_pressed('delete'):
        hapus()
    
    
    c.imshow("Rekam Kaki PEBETA (11 Servo)", canvas)
    if c.waitKey(1) & 0xFF == ord('q'):
        break

# Tutup koneksi dan window saat keluar
ser_nano.close()
c.destroyAllWindows()
print("Program dihentikan. Koneksi serial ditutup.")
