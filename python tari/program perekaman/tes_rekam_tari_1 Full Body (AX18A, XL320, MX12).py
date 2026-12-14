import serial
import os
import keyboard as kb
import time
import cv2 as c
import numpy as np


# derajat eror : 65535
# --- Penyesuaian ---
# Arduino mengirim 11 data servo (ID 5 s/d 15)
JUMLAH_SERVO = 17
servo = [0] * JUMLAH_SERVO  # List untuk 11 nilai servo
temp = [0] * JUMLAH_SERVO   # List untuk 11 nilai temp

temp_eror = [0]*JUMLAH_SERVO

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
    id_servo_str = "ID:       1     17   18    19   20    21   22   23   24   25   26    27   28   29   30   31   32"

    id_servo_tangan_kanan = "tangan Kanan  :  19   21   23    25   27   29"
    id_servo_tangan_kiri =  "tangan Kiri   :  18   20   22    24   26   28"
    id_servo_leher =        "leher         :  30    31    32"
    id_servo_pinggang =     "pinggang      :  1    17"

    
    
    c.putText(canvas, id_servo_str, (20, 100), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)

    # Menampilkan nilai derajat
    if len(servo_data) == JUMLAH_SERVO:
        data_servo_kanan = [servo_data[3], servo_data[5], servo_data[7], servo_data[9], servo_data[11], servo_data[13]]
        data_servo_kiri = [servo_data[2], servo_data[4], servo_data[6], servo_data[8], servo_data[10], servo_data[12]]
        data_servo_leher = [servo_data[14], servo_data[15], servo_data[16]]
        data_servo_pinggang = [servo_data[0], servo_data[1]]
        # Format string agar lurus secara vertikal
        derajat_str_kanan = "Derajat Kanan :  " + " ".join([f"{s: <4}" for s in data_servo_kanan])
        derajat_str_kiri =  "Derajat Kiri  :  " + " ".join([f"{s: <4}" for s in data_servo_kiri])
        derajat_str_leher = "Derajat Leher :  " + " ".join([f"{s: <4}" for s in data_servo_leher])
        derajat_str_pinggang = "Derajat Pinggang :  " + " ".join([f"{s: <4}" for s in data_servo_pinggang])
        derajat_str = "Derajat: " + " ".join([f"{s: <4}" for s in servo_data])
    else:
        derajat_str = "Menunggu data..."
        
    c.putText(canvas, derajat_str, (20, 120), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    c.putText(canvas, id_servo_tangan_kanan, (480, 160), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    c.putText(canvas, derajat_str_kanan, (480, 180), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    c.putText(canvas, id_servo_tangan_kiri, (20, 160), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    c.putText(canvas, derajat_str_kiri, (20, 180), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    c.putText(canvas, id_servo_pinggang, (20, 220), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    c.putText(canvas, derajat_str_pinggang, (20, 240), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    c.putText(canvas, id_servo_leher, (20, 280), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    c.putText(canvas, derajat_str_leher, (20, 300), c.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)


    
    # Teks "tangan" yang lama dihapus karena tidak lagi relevan dengan 11 servo


rekam = False
z_pressed_sebelumnya = False # Variabel untuk state tombol 'z'
perubahan = 50 # Variabel untuk menghitung perubahan

hapus() # Tampilkan instruksi awal

while True:
    line = ""
    try:
        line = ser_nano.readline().decode('utf-8')
    except Exception as e:
        print(f"Error membaca serial: {e}")
        time.sleep(0.1)
        break
        
    parts = line.strip().split(',')
    canvas = np.zeros((400, 960, 3), dtype=np.uint8) # Canvas bisa dikecilkan
    
    # --- Penyesuaian ---
    # Kode Arduino mengirim 11 nilai + 1 koma di akhir, jadi total 12 'parts' (part terakhir kosong)
    if len(parts) == 17: 
        try:
            for i in range(JUMLAH_SERVO): # Ambil 11 data pertama
                if int(parts[i]) == 65535: # Cek nilai eror
                    servo[i] = temp_eror[i]  # Gunakan nilai eror terakhir yang valid
                else : 
                    temp_eror[i] = int(parts[i])
                    servo[i] = int(parts[i])
            
            # Logika 'rekam' (merekam perubahan)
            if rekam:
                # Cek apakah ada perubahan signifikan
                perubahan_terdeteksi = False
                for i in range(JUMLAH_SERVO):
                    if (servo[i] >= temp[i] + perubahan) or (servo[i] <= temp[i] - perubahan):
                        perubahan_terdeteksi = True
                        break # Cukup satu perubahan
                
                if perubahan_terdeteksi:
                    print("ID Servo : 1  17  18  19  20,  21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32")
                    derajat_str_terminal = ", ".join([f"{s: <4}" for s in servo])
                    print("  Derajat: {" f"{derajat_str_terminal}""}")
                    temp = servo.copy()
                    
        except ValueError: 
            pass # Abaikan saja data yang rusak
        except Exception as e:
            print(f"Error parsing data: {e}")

    # Panggil fungsi cv yang sudah diperbarui
    instruksi_cv(canvas, servo)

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
    
    
    c.imshow("Rekam tangan RATARO", canvas)
    if c.waitKey(1) & 0xFF == ord('q'):
        break

# Tutup koneksi dan window saat keluar
ser_nano.close()
c.destroyAllWindows()
print("Program dihentikan. Koneksi serial ditutup.")
