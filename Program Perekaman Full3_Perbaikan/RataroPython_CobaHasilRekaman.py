import subprocess
import os
import time
import pyautogui
import pygetwindow as gw
import pytesseract
import time
from PIL import Image
import uiautomation as auto
import signal

def open_robotis_ide():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    app_path = os.path.join(current_dir, "ROBOTIS\ROBOTIS_OpenCM.exe")
    sketch_path = os.path.join(current_dir, "RataroArduino_CobaHasilRekaman_Body\RataroArduino_CobaHasilRekaman_Body.ino")
    print("Mencoba membuka ROBOTIS IDE...")
    if os.path.exists(sketch_path):
        print("Silahkan Sesuaikan com dan Upload kode ke OpenCM melalui ROBOTIS IDE.")
        subprocess.Popen([app_path, sketch_path])
        print("✅ Aplikasi sedang dibuka.")
        time.sleep(3) # 2. Tunggu aplikasi loading (misal 10 detik - sesuaikan dengan kecepatan PC)
        window = auto.WindowControl(RegexName=".*ROBOTIS OpenCM.*")
        window.SetFocus()
    else:
        print(f"❌ Error: File .ino tidak ditemukan:\n{sketch_path}")
        exit()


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


current_dir = os.path.dirname(os.path.abspath(__file__))
file_frame = os.path.join(current_dir, "RataroArduino_CobaHasilRekaman_Body\RataroArduino_CobaHasilRekaman_Body.ino")
main_file =  os.path.join(current_dir, "RataroArduino_CobaHasilRekaman_Body\main_Logic.ino")


frame = []
with open(file_frame, 'r') as file_read:
    content = file_read.read()
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Daftar frame yang ada:") # tampilkan daftar frame yang ada
    i = 0
    for line in content.splitlines():
        if line.startswith("const word ") and line.endswith("[][17] ={"):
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
            print("Silahkan Upload kode ke OpenCM melalui ROBOTIS IDE, lalu close aplikasinya setelah selesai secara manual.")
            for i in range(5, 0, -1):
                print(f"⏳ Membuka ROBOTIS IDE dalam {i} detik...   ", end='\r', flush=True)
                time.sleep(1)
            
            
        else:
            print("Nomor urutan frame tidak valid.")
    except ValueError:
        print("Input harus berupa nomor urutan frame.")

print(f"Selesai")