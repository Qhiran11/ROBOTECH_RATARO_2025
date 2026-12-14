import serial
import os
import keyboard as kb
import cv2 as c
import numpy as np
import subprocess
import time
import pyautogui
import serial.tools.list_ports
import pygetwindow as gw
import pytesseract
import time
from PIL import Image
import signal
import uiautomation as auto

os.system("cls")
def hapus():
    os.system("cls")
    print("Program untuk membaca derajat servo dari OpenCM")
    print("Pastikan OpenCM sudah di-upload dengan kode yang sesuai (11 servo)")
    print("Tekan 'z' untuk menampilkan/menghentikan derajat servo di terminal")
    print("Tekan 'delete' untuk membersihkan layar")
    print("Tekan 'q' pada jendela OpenCV untuk keluar")
    print("Tekan 'x' untuk menghentikan perekaman")


def instruksi_cv(canvas, servo_data):
    c.putText(canvas, "Program untuk membaca derajat servo dari OpenCM (11 Servo)",(20, 20),                        c.FONT_HERSHEY_SIMPLEX,0.5, (0, 255, 0), 1)
    c.putText(canvas, "Pastikan OpenCM sudah di-upload dengan kode yang sesuai",(20, 40),                           c.FONT_HERSHEY_SIMPLEX,0.5, (0, 255, 0), 1)
    c.putText(canvas, "Tekan 'z' untuk rekam, 'x' untuk stop, 'delete' untuk clear, dan 'q' untuk keluar",(20, 60), c.FONT_HERSHEY_SIMPLEX,0.5, (0, 255, 0), 1)

    # Menampilkan nilai derajat
    if len(servo_data) == JUMLAH_SERVO:
        data_servo_kanan = [servo_data[3], servo_data[5], servo_data[7], servo_data[9], servo_data[11], servo_data[13]]
        data_servo_kiri = [servo_data[2], servo_data[4], servo_data[6], servo_data[8], servo_data[10], servo_data[12]]
        data_servo_leher = [servo_data[14], servo_data[15], servo_data[16]]
        data_servo_pinggang = [servo_data[0], servo_data[1]]
        # Format string agar lurus secara vertikal
        id_servo_tangan_kanan = "Tangan Kanan  :  19   21   23    25   27   29"
        derajat_str_kanan =     "Derajat Kanan :  " + " ".join([f"{s: <4}" for s in data_servo_kanan])
        id_servo_tangan_kiri =  "Tangan Kiri   :  18   20   22    24   26   28"
        derajat_str_kiri =      "Derajat Kiri  :  " + " ".join([f"{s: <4}" for s in data_servo_kiri])
        id_servo_leher =        "Leher & Kepala         :  30    31    32"
        derajat_str_leher =     "Derajat Leher & Kepala :  " + " ".join([f"{s: <4}" for s in data_servo_leher])
        id_servo_pinggang =     "Pinggang         :   1    17"
        derajat_str_pinggang =  "Derajat Pinggang :  " + " ".join([f"{s: <4}" for s in data_servo_pinggang])
        id_servo_str =  "ID     :  1    17   18    19   20    21   22   23   24   25   26    27   28    29   30   31   32"
        derajat_str =   "Derajat: " + " ".join([f"{s: <4}" for s in servo_data])
    else:
        derajat_str = "Menunggu data..."
    
    c.putText(canvas, id_servo_str, (20, 100),              c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    c.putText(canvas, derajat_str, (20, 120),               c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    c.putText(canvas, id_servo_tangan_kanan, (480, 160),    c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    c.putText(canvas, derajat_str_kanan, (480, 180),        c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    c.putText(canvas, id_servo_tangan_kiri, (20, 160),      c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    c.putText(canvas, derajat_str_kiri, (20, 180),          c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    c.putText(canvas, id_servo_pinggang, (20, 220),         c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    c.putText(canvas, derajat_str_pinggang, (20, 240),      c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    c.putText(canvas, id_servo_leher, (20, 280),            c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    c.putText(canvas, derajat_str_leher, (20, 300),         c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    


    
    # Teks "tangan" yang lama dihapus karena tidak lagi relevan dengan 11 servo


def gambarLogo(canvas):
    current_dir1 = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(current_dir1, "LOGO\IRIS3.png")
    image_path2 = os.path.join(current_dir1, "LOGO\RATARO.png")
    # ==================================================================================================
    img2 = c.imread(image_path2)
    img = c.imread(image_path)
    if img is not None:
        h_img, w_img = img.shape[:2]
        scale_w = canvas_w / w_img 
        scale_h = canvas_h / h_img
        scale = min(scale_w, scale_h) 
        new_w = int((w_img * scale)-250)
        new_h = int((h_img * scale)-250)
        img_resized = c.resize(img, (new_w, new_h))
        y_offset = canvas_h - new_h - 50
        x_offset = canvas_w - new_w - 80
        # roi = canvas[y_offset:y_offset+new_h, x_offset:x_offset+new_w] #lokasi gambar pada canvas
        roi = canvas[y_offset:y_offset+new_h, x_offset:x_offset+new_w] #lokasi gambar pada canvas
    
        # 2. Tentukan tingkat transparansi (Alpha)
        # 0.0 = Gambar hilang total (100% transparan)
        # 0.3 = Gambar terlihat tipis (30% terlihat)
        # 0.7 = Gambar terlihat jelas (70% terlihat)
        # 1.0 = Gambar solid (tidak transparan)
        alpha = 1.0

        if roi.shape[:2] == img_resized.shape[:2]:
            blended = c.addWeighted(img_resized, alpha, roi, 1 - alpha, 0)
            canvas[y_offset:y_offset+new_h, x_offset:x_offset+new_w] = blended
    if img2 is not None:
        h_img2, w_img2 = img2.shape[:2]
        scale_w2 = canvas_w / w_img2 
        scale_h2 = canvas_h / h_img2
        scale2 = min(scale_w2, scale_h2) 
        new_w2 = int((w_img2 * scale2)-228)
        new_h2 = int((h_img2 * scale2)-228)
        img_resized2 = c.resize(img2, (new_w2, new_h2))
        y_offset2 = canvas_h - new_h2 - 40
        x_offset2 = canvas_w - new_w2 - 300
        roi2 = canvas[y_offset2:y_offset2+new_h2, x_offset2:x_offset2+new_w2] #lokasi gambar pada canvas
    
        # 2. Tentukan tingkat transparansi (Alpha)
        # 0.0 = Gambar hilang total (100% transparan)
        # 0.3 = Gambar terlihat tipis (30% terlihat)
        # 0.7 = Gambar terlihat jelas (70% terlihat)
        # 1.0 = Gambar solid (tidak transparan)
        alpha2 = 1.0

        if roi2.shape[:2] == img_resized2.shape[:2]:
            blended2 = c.addWeighted(img_resized2, alpha2, roi2, 1 - alpha2, 0)
            canvas[y_offset2:y_offset2+new_h2, x_offset2:x_offset2+new_w2] = blended2
    

def detect_done_ocr_narrow():
    windows = gw.getWindowsWithTitle('ROBOTIS OpenCM')
    if not windows:
        print("❌ Jendela Robotis OpenCM tidak ditemukan")
        return False
    
    win = windows[0]
    try:
        win.activate()
    except:
        pass # Abaikan error jika jendela sudah aktif
    
    time.sleep(0.5)
    x, y, w, h = win.left, win.top, win.width, win.height
    crop_height = 200 
    crop_y = y + h - crop_height
    region = (x, crop_y, w, crop_height)
    try:
        screenshot = pyautogui.screenshot(region=region)
        text = pytesseract.image_to_string(screenshot, config='--psm 6').strip()

        print(f"--- Teks terbaca di area bawah ---\n{text}\n----------------------------------")
        
        if "Done" in text:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("✅ DETEKSI SUKSES via OCR (Area Bawah)")
            print("Upload selesai terdeteksi. Keluar dari loop.")
            return True
        
    except Exception as e:
        print(f"❌ Terjadi kesalahan saat OCR: {e}")
    
    return False


def cek_com_ports():
    PORT = []
    ports = serial.tools.list_ports.comports() # Mengambil daftar port yang terhubung
    if not ports:
        print("❌ Tidak ada perangkat COM/Serial yang terdeteksi.")
        exit()
    print(f"✅ Ditemukan {len(ports)} perangkat aktif:\n")
    i = 1
    for port in ports:
        # port.device = Nama port (COM1, COM3, /dev/ttyUSB0, dll)
        # port.description = Nama perangkat (Arduino, USB Serial, dll)
        # port.hwid = ID Hardware (VID:PID)
        
        print(f"{i}.🔌 Port : {port.device} | Deskripsi  : {port.description}")
        i += 1
        PORT.append(port.device)
    while True:
        port = input("\nMasukkan port yang digunakan (misal COM3/0 untuk keluar)  : ")
        if not port.isdigit():
            print("Input harus berupa nomor urutan port.")
            index = -1
        else:
            index = int(port) - 1
        
        if 0 <= index < len(PORT):
            port = PORT[index]
            print(f"Memilih port : '{port}'")
            break
        elif port.lower() == '0':
            print("Keluar dari program.")
            os.system('cls' if os.name == 'nt' else 'clear')
            exit()

        else:
            print("Nomor urutan frame tidak valid.")
        
    return port

  # Sesuaikan dengan port Arduino Anda


def open_robotis_ide():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    app_path = os.path.join(current_dir, "ROBOTIS\ROBOTIS_OpenCM.exe")
    sketch_path = os.path.join(current_dir, "RataroArduino_MulaiRekaman_Body\RataroArduino_MulaiRekaman_Body.ino")
    print("Mencoba membuka ROBOTIS IDE...")
    if os.path.exists(sketch_path):
        subprocess.Popen([app_path, sketch_path])
        print("✅ Perintah terkirim! Aplikasi sedang dibuka.")
        time.sleep(3)
        try:
            window = auto.WindowControl(RegexName=".*ROBOTIS OpenCM.*")
            window.SetFocus()
            pid = window.ProcessId
        except Exception as e:
            print(f"❌ Gagal menemukan jendela ROBOTIS OpenCM: {e}")
            exit()
        print("Mengirim perintah upload...")
        pyautogui.hotkey('ctrl', 'u') # 3. Kirim shortcut keyboard untuk upload (Biasanya Ctrl + U)
        for i in range(15): # Coba 20 kali
            if detect_done_ocr_narrow():
                break
            time.sleep(0.1) # Tunggu 3 detik sebelum coba lagi
        
        if detect_done_ocr_narrow() == False:
            os.kill(pid, signal.SIGTERM)
            os.system('cls' if os.name == 'nt' else 'clear')
            print("⏳ Waktu habis. Teks z'Done' tidak terdeteksi dalam waktu yang ditentukan.")
            print(" SILAHKAN SESUAIKAN KODE PADA ROBOTISOPENCM DENGAN MANUAL ")
            subprocess.Popen([app_path, sketch_path])
            exit()
        else :
            print("Menutup aplikasi...")
            os.kill(pid, signal.SIGTERM) # 5. Tutup aplikasi (Alt + F4)

    else:
        print(f"❌ Error: File .ino tidak ditemukan:\n{sketch_path}")



JUMLAH_SERVO = 17
servo = [0] * JUMLAH_SERVO  # List untuk 11 nilai servo
servo0 = [0] * JUMLAH_SERVO  # List untuk 11 nilai servo awal
temp = [0] * JUMLAH_SERVO   # List untuk 11 nilai temp
temp_eror = [0]*JUMLAH_SERVO
OPENCM_PORT = "COM21"
nama_frame = ""
rekam = False
perubahan = 10 # Variabel untuk menghitung perubahan
last_move_time = 0
current_dir1 = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir1, "RataroArduino_CobaHasilRekaman_Body\RataroArduino_CobaHasilRekaman_Body.ino")
ganti_jendela = False


open_robotis_ide()
try:
    print(f"Mencoba terhubung ke {OPENCM_PORT}...")
    time.sleep(0.2)
    ser_nano = serial.Serial(OPENCM_PORT, 9600, timeout=0.1)
    print("Terhubung. Menunggu data...")
except serial.SerialException as e:
    print(f"[FATAL] Gagal terhubung ke port serial: {e}")
    OPENCM_PORT = cek_com_ports()
    ser_nano = serial.Serial(OPENCM_PORT, 9600, timeout=0.1)
    
os.system("cls")
hapus() 

#==== ███╗   ███╗ █████╗ ██╗███╗   ██╗    ██╗      ██████╗  ██████╗ ██████╗ ==================================================
#==== ████╗ ████║██╔══██╗██║████╗  ██║    ██║     ██╔═══██╗██╔═══██╗██╔══██╗ =================================================
#==== ██╔████╔██║███████║██║██╔██╗ ██║    ██║     ██║   ██║██║   ██║██████╔╝ =================================================
#==== ██║╚██╔╝██║██╔══██║██║██║╚██╗██║    ██║     ██║   ██║██║   ██║██╔═══╝ ==================================================
#==== ██║ ╚═╝ ██║██║  ██║██║██║ ╚████║    ███████╗╚██████╔╝╚██████╔╝██║ ======================================================    
#==== ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝    ╚══════╝ ╚═════╝  ╚═════╝ ╚═╝ ======================================================    

while True:
    line = ""
    try:
        line = ser_nano.readline().decode('utf-8')
    except Exception as e:
        print(f"Error membaca serial: {e}")
        time.sleep(0.1)
        break
        
    parts = line.strip().split(',')
    canvas_h, canvas_w = 400, 960
    canvas = np.zeros((canvas_h, canvas_w, 3), dtype=np.uint8)
    
        
    # ==================================================================================================
    if servo == servo0: c.putText(canvas, "SERVO TIDAK TERHUBUNG", (660, 395), c.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    else: c.putText(canvas, "SERVO TERHUBUNG", (660, 395), c.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    # ==================================================================================================
    if len(parts) == JUMLAH_SERVO: # Kode Arduino mengirim 11 nilai + 1 koma di akhir, jadi total 12 'parts' (part terakhir kosong) ===============
        try:
            for i in range(JUMLAH_SERVO): # 
                if int(parts[i]) == 65535: # Cek nilai eror
                    servo[i] = temp_eror[i]  # Gunakan nilai eror terakhir yang valid
                else : 
                    temp_eror[i] = int(parts[i])
                    servo[i] = int(parts[i])
            
            # Logika 'rekam' (merekam perubahan) ==================================================================================================================================================================================================================================================================================================================== 
            if rekam:
                c.putText(canvas, "REKAM MENYALA", (700, 20), c.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                for i in range(JUMLAH_SERVO):
                    if (servo[i] >= temp[i] + perubahan) or (servo[i] <= temp[i] - perubahan):
                        print(f"Derajat {servo}")
                        temp = servo.copy()
                        last_move_time = time.time()
                        with open(file_path, 'a') as file:
                            file.write("  {")
                            file.write(f"{servo[0]}, {servo[1]}, {servo[2]}, {servo[3]}, {servo[4]}, {servo[5]}, {servo[6]}, {servo[7]}, {servo[8]}, {servo[9]}, {servo[10]}, {servo[11]}, {servo[12]}, {servo[13]}, {servo[14]}, {servo[15]}, {servo[16]}")
                            file.write("},\n")
            else: c.putText(canvas, "REKAM MATI", (700, 20), c.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            # ==================================================================================================================================================================================================================================================================================================================== 
        except ValueError: 
            pass # Abaikan saja data yang rusak
        except Exception as e:
            print(f"Error parsing data: {e}")
        
        if kb.is_pressed('z') and not rekam:
            pyautogui.hotkey('alt', 'tab')
            print("\n--- Rekam DIMULAI ---")
            nama_frame = input("Masukkan nama frame : ")
            tempName = nama_frame
            nama_frame = f"const word {nama_frame}[][17] ="
            with open(file_path, 'r') as file_read:
                content = file_read.read()
                while nama_frame in content:
                    print(f"Data '{tempName}' sudah ada.")
                    nama_frame = input("Masukkan nama yang lain : ")
                    tempName = nama_frame
                    nama_frame = f"const word {nama_frame}[][17] ="
                    with open(file_path, 'r') as file_read:
                        content = file_read.read()
                
                rekam = True # Toggle (membalik nilai True/False)
                with open(file_path, 'a') as file:
                    file.write(f"{nama_frame}")
                    file.write("{")
                    file.write(f"\n")
                print(f"Rekam dimulai untuk frame '{nama_frame}'")
            window = auto.WindowControl(RegexName=".*Rekam Body RATARO.*");window.SetFocus()

        if (kb.is_pressed('x') and rekam)and rekam:
            rekam = False
            print("Rekam dihentikan")
            with open(file_path, 'rb+') as file:
                file.seek(-3, os.SEEK_END) # Pindahkan kursor 2 byte dari akhir file
                file.truncate()# Potong (hapus) file dari posisi kursor tersebut
            with open(file_path, 'a') as file:
                file.write("\n};\n\n\n")
     
                    
        if kb.is_pressed('delete'):
            hapus()
        

    ################################################################################################################################################################################################
    # =================================================================================================================================================================
    instruksi_cv(canvas, servo)
    gambarLogo(canvas)
    c.imshow("Rekam Body RATARO", canvas)
    if c.waitKey(1) & 0xFF == ord('q'):
        break
    
    
    if not ganti_jendela: 
        time.sleep(0.5)
        window = auto.WindowControl(RegexName=".*Rekam Body RATARO.*")
        window.SetFocus()
        ganti_jendela = True


# Tutup koneksi dan window saat keluar
ser_nano.close()
c.destroyAllWindows()
os.system('cls')
print("Program dihentikan. Koneksi serial ditutup.")
