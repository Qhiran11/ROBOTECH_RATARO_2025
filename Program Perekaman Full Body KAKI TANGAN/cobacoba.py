# import psutil

# def kill_opencm():
#     for p in psutil.process_iter(['pid', 'name']):
#         if p.info['name'] and "ROBOTIS_OpenCM" in p.info['name']:
#             print("🛑 Kill:", p.info['name'])
#             p.kill()


# kill_opencm()

# =====================================================================================================

# import pygetwindow as gw

# for w in gw.getAllTitles():
#     if w.strip():
#         print(w)

# =====================================================================================================

# import uiautomation as auto

# def detect_done_ui():
#     window = auto.WindowControl(searchDepth=5, Name=r"RataroArduino_MulaiRekaman_Body | ROBOTIS OpenCM ${version}")

#     if not window.Exists(3):
#         print("❌ Window OpenCM tidak ditemukan")
#         return False
#     else:
#         for ctrl in window.GetChildren():
#             try:
#                 name = ctrl.Name
#                 if name and "Done downloading" in name:
#                     print("✅ Upload BERHASIL terdeteksi (UI Automation)")
#                     return True
#                 else:
#                     print("⏳ Belum selesai, menunggu...")
#             except:
#                 pass

#     return False

# detect_done_ui()


# =====================================================================================================

# import uiautomation as auto
# import time

# def detect_done_ui_smart():
#     print("Mencari jendela OpenCM...")
#     # Gunakan Regex untuk nama jendela agar lebih fleksibel terhadap versi/nama file
#     window = auto.WindowControl(RegexName=".*ROBOTIS OpenCM.*", searchDepth=5)

#     if not window.Exists(3):
#         print("❌ Window OpenCM tidak ditemukan!")
#         return False
    
#     print(f"✅ Jendela ditemukan: {window.Name}")
#     print("⏳ Sedang memantau status upload...")

#     # Kita coba cari elemen Teks atau Edit apapun yang mengandung kata "Done"
#     # searchDepth=10 artinya mencari sampai kedalaman 10 layer ke bawah
#     # SubName artinya mencari teks yang "mengandung" kata tersebut
    
#     # Coba cari sebagai TextControl (Label)
#     target_text = window.TextControl(SubName="Done downloading", searchDepth=15)
    
#     # Coba cari sebagai EditControl (Kadang status bar dianggap input text)
#     target_edit = window.EditControl(SubName="Done downloading", searchDepth=15)

#     # Cek keberadaan
#     if target_text.Exists(0.5) or target_edit.Exists(0.5):
#         print("✅ Upload BERHASIL terdeteksi! (Teks ditemukan)")
#         return True
#     else:
#         # Debugging: Jika gagal, print semua teks yang terlihat di jendela
#         # Ini membantu kita tahu, teks "Done" itu terbaca sebagai apa
#         # print("Debug: Teks tidak ketemu. Mencoba dump semua teks...")
#         # for item in window.GetChildren():
#         #      print(item.Name)
#         return False

# # Loop pemantauan sederhana
# for i in range(10):
#     if detect_done_ui_smart():
#         break
#     time.sleep(1)


# =====================================================================================================



# import uiautomation as auto

# def inspect_window_contents():
#     window = auto.WindowControl(RegexName=".*ROBOTIS OpenCM.*")
#     if window.Exists(3):
#         print(f"--- ISI JENDELA: {window.Name} ---")        
#         auto.LogControl(window) 
#         return
#     else:
#         print("Jendela tidak ada.")
#         return

# inspect_window_contents()



# import uiautomation as auto
# import os
# import signal

# def inspect_window_contents():
#     # Mencari jendela yang judulnya mengandung "ROBOTIS OpenCM"
#     window = auto.WindowControl(RegexName=".*ROBOTIS OpenCM.*")

#     if window.Exists(3, 1): # Coba cari selama 3 detik, interval 1 detik
#         print(f"--- ISI JENDELA: {window.Name} ---")        
        
#         # Log elemen UI (Opsional, ini akan print banyak teks ke terminal)
#         # auto.LogControl(window) 

#         # --- PERBAIKAN DI SINI ---
#         try:
#             # Cara 1: Menutup jendela secara halus (seperti klik tombol X)
#             if window.GetWindowPattern():
#                 window.GetWindowPattern().Close()
#                 print("Perintah Close dikirim ke jendela.")
#             else:
#                 # Cara 2: Jika Pattern tidak ketemu, coba kill via Process ID
#                 pid = window.ProcessId
#                 os.kill(pid, signal.SIGTERM)
#                 print(f"Proses dengan PID {pid} dimatikan paksa.")
                
#         except Exception as e:
#             print(f"Gagal menutup jendela: {e}")
            
#         return
#     else:
#         print("Jendela tidak ditemukan.")
#         exit()

# # Menjalankan fungsi
# if __name__ == "__main__":
#     inspect_window_contents()

# =====================================================================================================


import pygetwindow as gw
import pyautogui
import pytesseract
import time
from PIL import Image

# Path ke tesseract exe (Wajib disesuaikan jika di Windows)
# Jika path ini sudah ada di Environment Variables, baris ini bisa dikomentari.
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def detect_done_ocr_narrow():
    # 1. Cari Jendela
    windows = gw.getWindowsWithTitle('ROBOTIS OpenCM')
    if not windows:
        print("❌ Jendela Robotis OpenCM tidak ditemukan")
        return False
    
    win = windows[0]
    
    # Pastikan jendela aktif dan di depan (opsional, kadang membantu)
    try:
        win.activate()
    except:
        pass # Abaikan error jika jendela sudah aktif
    
    time.sleep(0.5) # Beri waktu sejenak agar jendela fokus

    # 2. Tentukan Area Screenshot (Fokus pada Bagian Bawah)
    # Ambil koordinat dan ukuran jendela: left, top, width, height
    x, y, w, h = win.left, win.top, win.width, win.height
    
    # --- MODIFIKASI AREA PEMBACAAN DI SINI ---
    # Kita ingin mengambil area dari tengah ke bawah, atau lebih spesifik lagi,
    # hanya area status bar di bawah. Mari kita ambil 100 pixel terbawah.
    
    # Tinggi area yang akan dicrop (misal 100 pixel dari bawah)
    crop_height = 100 
    
    # Hitung koordinat 'top' baru untuk area crop
    # Mulai dari (posisi atas jendela + tinggi jendela) dikurangi tinggi area crop
    crop_y = y + h - crop_height
    
    # Tentukan region (left, top, width, height)
    # x = tetap sisi kiri jendela
    # y = crop_y yang baru dihitung
    # w = tetap lebar jendela
    # h = crop_height
    region = (x, crop_y, w, crop_height)
    
    # 3. Ambil Screenshot pada Area Tersebut
    try:
        screenshot = pyautogui.screenshot(region=region)
        
        # Opsi: Simpan screenshot untuk debug (cek apakah areanya benar)
        # screenshot.save("debug_crop_area.png") 
        # print("Debug: Screenshot area bawah disimpan sebagai 'debug_crop_area.png'")

        # 4. Baca Teks dengan OCR
        # Gunakan konfigurasi --psm 6 (Assume a single uniform block of text) 
        # atau --psm 3 (Fully automatic page segmentation, but no OSD) untuk hasil yang lebih baik pada area ini.
        # --psm 7 (Treat the image as a single text line) mungkin kurang pas jika ada log multi-baris.
        text = pytesseract.image_to_string(screenshot, config='--psm 6').strip()
        
        # Bersihkan teks dari karakter aneh (opsional, tapi membantu)
        # text = "".join([c for c in text if c.isalnum() or c in " .,:;[]-_()"])

        print(f"--- Teks terbaca di area bawah ---\n{text}\n----------------------------------")
        
        # Cek kata kunci
        if "Done" in text or "downloading" in text or "Upload" in text or "binary size" in text:
            print("✅ DETEKSI SUKSES via OCR (Area Bawah)")
            return True
        
    except Exception as e:
        print(f"❌ Terjadi kesalahan saat OCR: {e}")
    
    return False

# Loop pengujian
print("Memulai deteksi OCR pada area bawah jendela Robotis OpenCM...")
for i in range(20): # Coba 20 kali
    if detect_done_ocr_narrow():
        print("Upload selesai terdeteksi. Keluar dari loop.")
        break
    time.sleep(1) # Tunggu 1 detik sebelum mencoba lagi
else:
    print("⏳ Waktu habis. Teks 'Done' tidak terdeteksi dalam waktu yang ditentukan.")