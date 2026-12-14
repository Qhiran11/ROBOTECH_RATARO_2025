import subprocess
import os
import time
import pyautogui
import pygetwindow as gw
import pytesseract
import time
from PIL import Image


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
    crop_height = 100 
    crop_y = y + h - crop_height
    region = (x, crop_y, w, crop_height)
    try:
        screenshot = pyautogui.screenshot(region=region)
        text = pytesseract.image_to_string(screenshot, config='--psm 6').strip()

        print(f"--- Teks terbaca di area bawah ---\n{text}\n----------------------------------")
        
        if "Done" in text or "downloading" in text or "Upload" in text or "binary size" in text:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("✅ DETEKSI SUKSES via OCR (Area Bawah)")
            return True
        
    except Exception as e:
        print(f"❌ Terjadi kesalahan saat OCR: {e}")
    
    return False




def open_robotis_ide():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    app_path = os.path.join(current_dir, "ROBOTIS\ROBOTIS_OpenCM.exe")
    sketch_path = os.path.join(current_dir, "RataroArduino_CobaHasilRekaman_Body\RataroArduino_CobaHasilRekaman_Body.ino")
    print("\n=======================>\nMencoba membuka ROBOTIS IDE...")
    if os.path.exists(sketch_path):
        try:
            subprocess.Popen([app_path, sketch_path])
            print("✅ Perintah terkirim! Aplikasi sedang dibuka.")
            time.sleep(3) # 2. Tunggu aplikasi loading (misal 10 detik - sesuaikan dengan kecepatan PC)
            print("Mengirim perintah upload...")
            pyautogui.hotkey('ctrl', 'u') # 3. Kirim shortcut keyboard untuk upload (Biasanya Ctrl + U)
            for i in range(20): # Coba 20 kali
                if detect_done_ocr_narrow():
                    print("Upload selesai terdeteksi. Keluar dari loop.")
                    time.sleep(2)
                    pyautogui.hotkey('alt', 'f4') # 4. Tutup aplikasi setelah upload terdeteksi selesai
                    break
                time.sleep(1) # Tunggu 1 detik sebelum mencoba lagi
            
        except FileNotFoundError:
            print("❌ Error: Aplikasi ROBOTIS_OpenCM.exe tidak ditemukan di path tersebut.")
        except Exception as e:
            print(f"❌ Terjadi error lain: {e}")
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
# file_frame = r"C:\Users\YOGA\Documents\IRIS 2025\RATARO (KRSTI)\Program Perekaman Full\RataroArduino_CobaHasilRekaman_Body\RataroArduino_CobaHasilRekaman_Body.ino"
# main_file = r"C:\Users\YOGA\Documents\IRIS 2025\RATARO (KRSTI)\Program Perekaman Full\RataroArduino_CobaHasilRekaman_Body\main_Logic.ino"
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
        else:
            print("Nomor urutan frame tidak valid.")
    except ValueError:
        print("Input harus berupa nomor urutan frame.")

print(f"Selesai")






# import subprocess
# import os
# import time
# import pyautogui

# def open_robotis_ide():
#     app_path = r"C:\Users\YOGA\Downloads\App\ROBOTIS_OpenCM.exe"
#     # Pastikan sketch_path ini mengarah ke file .ino yang akan di-upload (biasanya main file)
#     sketch_path = r"C:\Users\YOGA\Documents\IRIS 2025\TARI\Program Perekaman Full\RataroArduino_CobaHasilRekaman_Body\RataroArduino_CobaHasilRekaman_Body.ino"
    
#     print("Mencoba membuka ROBOTIS IDE...")
#     if os.path.exists(sketch_path):
#         try:
#             # 1. Buka Aplikasi
#             subprocess.Popen([app_path, sketch_path])
#             print("✅ Perintah terkirim! Aplikasi sedang dibuka.")
            
#             # Waktu tunggu loading (tambah jika PC lambat)
#             time.sleep(10) 
            
#             print("Mengirim perintah upload...")
#             # 2. Upload (Ctrl + U)
#             pyautogui.hotkey('ctrl', 'u') 
            
#             # Tunggu proses compile & upload selesai (sesuaikan durasi)
#             time.sleep(15) 
            
#             print("Menutup aplikasi...")
#             # 3. Tutup (Alt + F4)
#             pyautogui.hotkey('alt', 'f4')
            
#         except FileNotFoundError:
#             print("❌ Error: Aplikasi ROBOTIS_OpenCM.exe tidak ditemukan.")
#         except Exception as e:
#             print(f"❌ Terjadi error lain: {e}")
#     else:
#         print(f"❌ Error: File .ino tidak ditemukan:\n{sketch_path}")


# def modifFrame(target_file, nama_gerakan):
    
#     try:
#         # 1. BACA isi file
#         with open(target_file, 'r', encoding='utf-8') as file:
#             lines = file.readlines()

#         # Cek apakah file memiliki minimal 38 baris
#         if len(lines) < 38:
#             print("❌ Error: File terlalu pendek (kurang dari 38 baris).")
#             return False

#         # 2. MODIFIKASI baris ke-38 (Index 37 karena dimulai dari 0)
#         # Kita format agar menjadi sintaks C++ yang valid, misal pemanggilan fungsi.
#         # Asumsi: Anda ingin memasukkan nama variabelnya saja atau full command.
#         # Di sini saya sesuaikan agar baris 38 berisi nama frame yang baru.
        
#         # PENTING: Sesuaikan format string di bawah ini dengan kodingan Arduino kamu
#         # Contoh jika di Arduino tertulis: playMotion(nama_frame);
#         command_baru = f"\tplayMotion({nama_gerakan}); // Auto-generated by Python\n" 
        
#         print(f"Mengganti baris 38 lama: {lines[37].strip()}")
#         lines[37] = command_baru 
#         print(f"Menjadi baris baru: {command_baru.strip()}")

#         # 3. TULIS KEMBALI ke file
#         with open(target_file, 'w', encoding='utf-8') as file:
#             file.writelines(lines)
            
#         print("✅ File berhasil dimodifikasi.")
#         return True

#     except Exception as e:
#         print(f"❌ Gagal memodifikasi file: {e}")
#         return False


# # --- BAGIAN UTAMA PROGRAM ---

# file_frame = r"C:\Users\YOGA\Documents\IRIS 2025\TARI\Program Perekaman Full\RataroArduino_CobaHasilRekaman_Body\RataroArduino_CobaHasilRekaman_Body.ino"
# main_file = r"C:\Users\YOGA\Documents\IRIS 2025\TARI\Program Perekaman Full\RataroArduino_CobaHasilRekaman_Body\main_Logic.ino"

# # Input awal
# raw_input_name = input("Masukkan nama frame (contoh: Jalan): ")

# # Format untuk pencarian di file definisi (word Nama[])
# search_name = f"word {raw_input_name}[]"

# with open(file_frame, 'r', encoding='utf-8') as file_read:
#     content = file_read.read()
    
#     # Loop validasi jika frame tidak ditemukan
#     while search_name not in content:
#         print(f"❌ Frame : '{search_name}' tidak ditemukan di library.")
#         raw_input_name = input("Masukkan nama frame yang benar : ")
#         search_name = f"word {raw_input_name}[]"
        
#         # Baca ulang file untuk memastikan (opsional jika file berubah, tapi good practice)
#         file_read.seek(0)
#         content = file_read.read()

#     # Jika loop selesai, berarti frame ditemukan
#     print(f"✅ Frame : '{search_name}' ditemukan!")
    
#     # Panggil fungsi modifFrame
#     # Kita kirim 'raw_input_name' agar bisa diformat menjadi kode C++ di dalam fungsi
#     if modifFrame(main_file, raw_input_name):
#         print(f"Memainkan frame : '{raw_input_name}'")
#         time.sleep(2)
#         # Jalankan IDE Robotis
#         open_robotis_ide()

# print(f"Selesai")

