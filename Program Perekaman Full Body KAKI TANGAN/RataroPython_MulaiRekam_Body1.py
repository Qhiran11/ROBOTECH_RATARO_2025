import serial
import os
import keyboard as kb
import cv2 as c
import numpy as np
import subprocess
import time
import pyautogui
import serial.tools.list_ports
import time
import signal
import uiautomation as auto
from CORE import canvas as cnvs



os.system("cls")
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
    
    # tutup semua jendela ROBOTIS OpenCM yang terbuka
    print("Mengecek dan Menutup semua jendela ROBOTIS OpenCM yang terbuka...")
    for window in auto.GetRootControl().GetChildren():
        if "ROBOTIS OpenCM" in window.Name:
            try:
                pid = window.ProcessId
                os.kill(pid, signal.SIGTERM)
                time.sleep(1)
            except Exception as e:
                pass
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
            if cnvs.detect_done_ocr_narrow():
                break
            elif cnvs.detect_done_ocr_narrow() == 11:
                break
            time.sleep(0.1) # Tunggu 3 detik sebelum coba lagi
        
        if cnvs.detect_done_ocr_narrow() == False or cnvs.detect_done_ocr_narrow() == 11:
            try :
                os.kill(pid, signal.SIGTERM)
                os.system('cls' if os.name == 'nt' else 'clear')
                print("⏳ Waktu habis")
                print(" SILAHKAN SESUAIKAN KODE DAN PORT PADA ROBOTIS OPENCM DENGAN MANUAL ")
                subprocess.Popen([app_path, sketch_path])
                time.sleep(3)
                exit()
            except Exception as e:
                os.kill(pid, signal.SIGTERM)
                exit()
        else :
            print("Menutup aplikasi...")
            try:
                os.kill(pid, signal.SIGTERM) # 5. Tutup aplikasi (Alt + F4)
            except Exception as e:
                pass

    else: 
        print(f"❌ Error: File .ino tidak ditemukan:\n{sketch_path}")


JUMLAH_SERVO = 29
servo = [0] * JUMLAH_SERVO  
servo0 = [0] * JUMLAH_SERVO  
servo1 = [65535] * JUMLAH_SERVO  
temp = [0] * JUMLAH_SERVO   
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
cnvs.IRIS() 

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
    canvas_h, canvas_w = 600, 1600
    canvas = np.zeros((canvas_h, canvas_w, 3), dtype=np.uint8)
    
        
    # ==================================================================================================
    if servo == servo0 or servo == servo1: c.putText(canvas, "SERVO TIDAK TERHUBUNG", (canvas_w // 2 - 130, 30), c.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    else: c.putText(canvas, "SERVO TERHUBUNG", (canvas_w // 2 - 130, 30), c.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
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
                c.putText(canvas, "REKAM MENYALA", (canvas_w - 200, 30), c.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                for i in range(JUMLAH_SERVO):
                    if (servo[i] >= temp[i] + perubahan) or (servo[i] <= temp[i] - perubahan):
                        print(f"Derajat {servo}")
                        temp = servo.copy()
                        last_move_time = time.time()
                        with open(file_path, 'a') as file:
                            file.write("  {")
                            file.write(f"{servo[0]}, {servo[1]}, {servo[2]}, {servo[3]}, {servo[4]}, {servo[5]}, {servo[6]}, {servo[7]}, {servo[8]}, {servo[9]}, {servo[10]}, {servo[11]}, {servo[12]}, {servo[13]}, {servo[14]}, {servo[15]}, {servo[16]}, {servo[17]}, {servo[18]}, {servo[19]}, {servo[20]}, {servo[21]}, {servo[22]}, {servo[23]}, {servo[24]}, {servo[25]}, {servo[26]}, {servo[27]}, {servo[28]}")
                            file.write("},\n")
            else: c.putText(canvas, "REKAM MATI", (canvas_w - 200, 30), c.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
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
            nama_frame = f"const word {nama_frame}[][29] ="
            with open(file_path, 'r') as file_read:
                content = file_read.read()
                while nama_frame in content:
                    print(f"Data '{tempName}' sudah ada.")
                    nama_frame = input("Masukkan nama yang lain : ")
                    tempName = nama_frame
                    nama_frame = f"const word {nama_frame}[][29] ="
                    with open(file_path, 'r') as file_read:
                        content = file_read.read()
                
                rekam = True # Toggle (membalik nilai True/False)
                with open(file_path, 'a') as file:
                    file.write(f"{nama_frame}")
                    file.write("{")
                    file.write(f"\n")
                print(f"Rekam dimulai untuk frame '{nama_frame}'")
            window = auto.WindowControl(RegexName=".*Rekam Body RATARO.*");window.SetFocus()

        if kb.is_pressed('x') and rekam:
            rekam = False
            print("Rekam dihentikan")
            with open(file_path, 'rb+') as file:
                file.seek(-3, os.SEEK_END) # Pindahkan kursor 2 byte dari akhir file
                file.truncate()# Potong (hapus) file dari posisi kursor tersebut
            with open(file_path, 'a') as file:
                file.write("\n};\n\n\n")
     
                    
        if kb.is_pressed('delete'):
            cnvs.hapus()
        
    else:c.putText(canvas, "REKAM MATI", (canvas_w - 200, 30), c.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    ################################################################################################################################################################################################
    # =================================================================================================================================================================
    cnvs.gambarLogo(canvas)
    cnvs.instruksi_cv(canvas, servo, JUMLAH_SERVO)
    c.imshow("Rekam Body RATARO  | IRIS 2025 ", canvas)
    if c.waitKey(1) & 0xFF == ord('q') and rekam:
        print("Rekam dihentikan")
        with open(file_path, 'rb+') as file:
            file.seek(-3, os.SEEK_END) # Pindahkan kursor 2 byte dari akhir file
            file.truncate()# Potong (hapus) file dari posisi kursor tersebut
        with open(file_path, 'a') as file:
            file.write("\n};\n\n\n")
        break
    elif c.waitKey(1) & 0xFF == ord('q') and not rekam:
        break
    
    
    if not ganti_jendela: 
        time.sleep(2)
        window = auto.WindowControl(RegexName=".*Rekam Body RATARO.*")
        window.SetFocus()
        ganti_jendela = True


# Tutup koneksi dan window saat keluar
ser_nano.close()
c.destroyAllWindows()
os.system('cls')
print("Program dihentikan. Koneksi serial ditutup.")
