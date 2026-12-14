import subprocess
import os
import time
import pyautogui
import pygetwindow as gw
import pytesseract
import time
from CORE import canvas as cnvs
import uiautomation as auto
import signal


def open_robotis_ide():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    app_path = os.path.join(current_dir, "ROBOTIS\ROBOTIS_OpenCM.exe")
    sketch_path = os.path.join(current_dir, "RataroArduino_CobaHasilRekaman_Body\RataroArduino_CobaHasilRekaman_Body.ino")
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


def ModifMainLogic(target_file, nama_gerakan):
    # Format baris baru menggunakan macro SET_UJI_FRAME
    baris_baru  = f"    SET_UJI_FRAME({nama_gerakan});\n"
    baris_baru2 = f"        PrevGoalPos[i] = {nama_gerakan}[0][i];\n"
    baris_baru3 = f"    MotionPagePlay((word*){nama_gerakan}[0], 2000, 0);//Penanda1\n"
    try:
        # 1. BACA isi file "target_file"
        with open(target_file, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        # 2. Cari baris yang ada kalimat "Frame_Uji = "
        for i, line in enumerate(lines):
            if "SET_UJI_FRAME(" in line:
                print(f"Mengganti baris di '{os.path.basename(target_file)}': {line.strip()}")
                # 3. Ganti baris tersebut dengan "baris_baru"
                lines[i] = baris_baru
                print(f"Menjadi: {baris_baru.strip()}")
                break

        for i, line2 in enumerate(lines):
            if "PrevGoalPos[i] = " in line2:
                print(f"Mengganti baris di '{os.path.basename(target_file)}': {line2.strip()}")
                # 3. Ganti baris tersebut dengan "baris_baru2"
                lines[i] = baris_baru2
                print(f"Menjadi: {baris_baru2.strip()}")
                break      
        
        for i, line3 in enumerate(lines):
            if "//Penanda1" in line3:
                print(f"Mengganti baris di '{os.path.basename(target_file)}': {line3.strip()}")
                # 3. Ganti baris tersebut dengan "baris_baru3"
                lines[i] = baris_baru3
                print(f"Menjadi: {baris_baru3.strip()}")        
                break

        # Tulis kembali semua baris ke file
        with open(target_file, 'w', encoding='utf-8') as file:
            file.writelines(lines)
        
        
    except Exception as e:
        print(f"❌ Gagal memodifikasi file: {e}")
        return False

# open_robotis_ide()


current_dir = os.path.dirname(os.path.abspath(__file__))
sketch_path = os.path.join(current_dir, "RataroArduino_MulaiRekaman_Body\RataroArduino_MulaiRekaman_Body.ino")


file_frame = os.path.join(current_dir, "RataroArduino_CobaHasilRekaman_Body\RataroArduino_CobaHasilRekaman_Body.ino")
main_file =  os.path.join(current_dir, "RataroArduino_CobaHasilRekaman_Body\main_Logic.ino")


frame = []
with open(file_frame, 'r') as file_read:
    content = file_read.read()
    os.system('cls' if os.name == 'nt' else 'clear')
    cnvs.IRIS()
    print("Daftar frame yang ada:") # tampilkan daftar frame yang ada
    i = 0
    for line in content.splitlines():
        if line.startswith("const word ") and line.endswith("[][29] ={"):
            i += 1
            print(f" {i}. {line[:-9]}")  # Menampilkan nama frame tanpa 'word ' dan '[]'
            frame.append(line[10:-9])
    
    print (f"\n=========================>\nFrame yang tersedia: {frame}")

    nama_frame = input("===> Masukkan nomor urutan frame yang ingin dimainkan: ")
    try:
        index = int(nama_frame) - 1
        if 0 <= index < len(frame):
            nama_frame = f"const word {frame[index]}[]"
            print(f"Memainkan frame : '{nama_frame}'")
            ModifMainLogic(main_file, frame[index])
            open_robotis_ide()
        else:
            print("Nomor urutan frame tidak valid.")
    except ValueError:
        print("Input harus berupa nomor urutan frame.")

print(f"Selesai")