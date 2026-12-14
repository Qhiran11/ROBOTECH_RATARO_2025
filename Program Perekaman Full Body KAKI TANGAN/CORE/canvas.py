import os
import cv2 as c
import time
import pytesseract
import pyautogui
import pygetwindow as gw


def hapus():
    os.system("cls")
    print("Program untuk membaca derajat servo dari OpenCM")
    print("Pastikan OpenCM sudah di-upload dengan kode yang sesuai (11 servo)")
    print("Tekan 'z' untuk menampilkan/menghentikan derajat servo di terminal")
    print("Tekan 'delete' untuk membersihkan layar")
    print("Tekan 'q' pada jendela OpenCV untuk keluar")
    print("Tekan 'x' untuk menghentikan perekaman")


def instruksi_cv(canvas, servo_data, JUMLAH_SERVO):
    canvas_h, canvas_w, _ = canvas.shape
    col_header = (0, 255, 255)
    font = c.FONT_HERSHEY_SIMPLEX

    # IRIS
    c.putText(canvas, "DIVISI INOVASI DAN RISET (IRIS) ROBOTECH TADULAKO 2025", (20, canvas_h - 15), font, 0.5, (200, 200, 200), 1)

    # Header Status
    c.putText(canvas, f"MONITORING RATARO ({JUMLAH_SERVO} SERVO)", (20, 30), font, 0.7, (0, 255, 0), 2)
    c.putText(canvas, "[Z] Rekam  |  [X] Stop  |  [DEL] Clear  |  [Q] Quit", (20, 60), font, 0.6, col_header, 1)
    list_id = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 1, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32]
    
    # Konfigurasi Font
    font = c.FONT_HERSHEY_SIMPLEX
    scale = 0.5  # Sedikit diperkecil agar muat 29 angka
    color = (255, 255, 255)
    col_val = (0, 255, 255) 
    
    # Konfigurasi Posisi
    y_id = 100         # Baris untuk ID
    y_val = 120        # Baris untuk Derajat
    posisi_x = 30
    start_x = 90 + posisi_x  # Posisi awal X
    gap = 50           # Jarak antar kolom (pixel)

    # Label Awal
    c.putText(canvas, "ID      : ", (posisi_x, y_id), font, scale, color, 1)
    c.putText(canvas, "Derajat : ", (posisi_x, y_val), font, scale, color, 1)

    # 2. Loop untuk menggambar per kolom (Paling Rapi)
    if len(servo_data) == len(list_id):
        for i in range(len(list_id)):
            
            pos_x = start_x + (i * gap)
            nilai_id = str(list_id[i]) 
            nilai_derajat = str(servo_data[i])
            # jika i ganjil warna text biru langit
            # if i % 2 == 0 :
            c.putText(canvas, nilai_id, (pos_x, y_id), font, scale, color, 1)
            
            c.putText(canvas, nilai_derajat, (pos_x, y_val), font, scale, col_val, 1)
        data_servo_kanan = [servo_data[15], servo_data[17], servo_data[19], servo_data[21], servo_data[23], servo_data[25]]
        data_servo_kiri = [servo_data[14], servo_data[16], servo_data[18], servo_data[20], servo_data[22], servo_data[24]]
        data_servo_leher = [servo_data[26], servo_data[27], servo_data[28]]
        data_servo_pinggang = [servo_data[12], servo_data[13]]
        data_servo_kaki_kanan = [servo_data[0], servo_data[2], servo_data[4], servo_data[6], servo_data[8], servo_data[10]]
        data_servo_kaki_kiri = [servo_data[1], servo_data[3], servo_data[5], servo_data[7], servo_data[9], servo_data[11]]
        
        id_servo_kaki_kanan =    "Kaki Kanan    :  5    7    9    11   13   15"
        derajat_str_kaki_kanan = "Derajat Kanan :  " + " ".join([f"{s: <4}" for s in data_servo_kaki_kanan])
        id_servo_kaki_kiri =     "Kaki Kiri     :  6    8   10   12   14   16"
        derajat_str_kaki_kiri =  "Derajat Kiri  :  " + " ".join([f"{s: <4}" for s in data_servo_kaki_kiri])

        jarak = 360
        jarak_y = 50
        id_servo_tangan_kanan = "Tangan Kanan :  19   21   23    25   27   29"
        derajat_str_kanan =     "Derajat Kanan :  " + " ".join([f"{s: <4}" for s in data_servo_kanan])
        (ukuran_width, ukuran_height), baseline = c.getTextSize(derajat_str_kanan, c.FONT_HERSHEY_SIMPLEX, 0.5, 1)
        c.putText(canvas, id_servo_tangan_kanan, (canvas_w-ukuran_width-jarak, 160 + jarak_y),    c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        c.putText(canvas, derajat_str_kanan, (canvas_w-ukuran_width-jarak , 180 + jarak_y),        c.FONT_HERSHEY_SIMPLEX, 0.5, col_val, 1)


        id_servo_tangan_kiri =  "Tangan Kiri  :  18   20   22    24   26   28"
        derajat_str_kiri =      "Derajat Kiri  :  " + " ".join([f"{s: <4}" for s in data_servo_kiri])
        c.putText(canvas, id_servo_tangan_kiri, (jarak, 160 + jarak_y),      c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        c.putText(canvas, derajat_str_kiri, (jarak, 180 + jarak_y),          c.FONT_HERSHEY_SIMPLEX, 0.5, col_val, 1)

        id_servo_pinggang =     "Pinggang         :   1    17"
        derajat_str_pinggang =  "Derajat Pinggang :  " + " ".join([f"{s: <4}" for s in data_servo_pinggang])
        (ukuran_width_pinggang, ukuran_height_pinggang), baseline_pinggang = c.getTextSize(derajat_str_pinggang, c.FONT_HERSHEY_SIMPLEX, 0.5, 1)
        c.putText(canvas, id_servo_pinggang, ((canvas_w//2) - (ukuran_width_pinggang//2), 240  + jarak_y), c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        c.putText(canvas, derajat_str_pinggang, ((canvas_w//2) - (ukuran_width_pinggang//2), 260 + jarak_y), c.FONT_HERSHEY_SIMPLEX, 0.5, col_val, 1)

        id_servo_leher =        "Leher & Kepala         :  30    31    32"
        derajat_str_leher =     "Derajat Leher & Kepala :  " + " ".join([f"{s: <4}" for s in data_servo_leher])
        (ukuran_width_leher, ukuran_height_leher), baseline_leher = c.getTextSize(derajat_str_leher, c.FONT_HERSHEY_SIMPLEX, 0.5, 1)
        c.putText(canvas, id_servo_leher, ((canvas_w//2) - (ukuran_width_leher//2), 300 + jarak_y), c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        c.putText(canvas, derajat_str_leher, ((canvas_w//2) - (ukuran_width_leher//2), 320 + jarak_y), c.FONT_HERSHEY_SIMPLEX, 0.5, col_val, 1)


        (ukuran_width_kaki, ukuran_height_kaki), baseline_kaki = c.getTextSize(derajat_str_kaki_kanan, c.FONT_HERSHEY_SIMPLEX, 0.5, 1)
        c.putText(canvas, id_servo_kaki_kanan, (canvas_w - ukuran_width_kaki - jarak, 360 + jarak_y + 20), c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        c.putText(canvas, derajat_str_kaki_kanan, (canvas_w - ukuran_width_kaki - jarak, 380 + jarak_y + 20), c.FONT_HERSHEY_SIMPLEX, 0.5, col_val, 1)

        # Kaki Kiri
        c.putText(canvas, id_servo_kaki_kiri, (jarak, 360 + jarak_y + 20),         c.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        c.putText(canvas, derajat_str_kaki_kiri, (jarak, 380 + jarak_y + 20),         c.FONT_HERSHEY_SIMPLEX, 0.5, col_val, 1)
 
    else:
        derajat_str = "Menunggu data..."
        c.putText(canvas, derajat_str, (posisi_x, y_val), font, scale, (0, 0, 255), 1)
    
    if c.waitKey(1) & 0xFF == ord('q'):
        exit()
    


def gambarLogo(canvas):
    canvas_h, canvas_w, _ = canvas.shape
    current_dir1 = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(current_dir1, "LOGO\IRIS3.png")
    image_path2 = os.path.join(current_dir1, "LOGO\RATARO.png")
    image_path3 = os.path.join(current_dir1, "LOGO\Logo Robotech.png")
    # ==================================================================================================
    img3 = c.imread(image_path3)
    img2 = c.imread(image_path2)
    img = c.imread(image_path)
    if img is not None:
        ukuran_resize = 260
        lokasi_y = 150 
        lokasi_x = canvas_w - ukuran_resize - 40
        img_resized = c.resize(img, (ukuran_resize, ukuran_resize))
        canvas[lokasi_y:lokasi_y+ukuran_resize, lokasi_x:lokasi_x+ukuran_resize] = img_resized
    
    if img2 is not None:
        ukuran_resize = 270
        lokasi_y = 140 
        img_resized2 = c.resize(img2, (ukuran_resize, ukuran_resize))
        canvas[lokasi_y:lokasi_y+ukuran_resize, 40:40+ukuran_resize] = img_resized2
    
    if img3 is not None:
        ukuran_resize = canvas_h - 80
        lokasi_y = canvas_h // 2 - ukuran_resize // 2
        lokasi_x = canvas_w // 2 - ukuran_resize // 2
        img_resized3 = c.resize(img3, (ukuran_resize, ukuran_resize))

        alpha = 0.3 
        beta = 0.07
        gamma = 0
        roi = canvas[lokasi_y:lokasi_y+ukuran_resize, lokasi_x:lokasi_x+ukuran_resize]
        blended = c.addWeighted(roi, alpha, img_resized3, beta, gamma)
        canvas[lokasi_y:lokasi_y+ukuran_resize, lokasi_x:lokasi_x+ukuran_resize] = blended
    # ==================================================================================================
    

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
        elif "Port is missing" or "unplug" in text:
            return 11
        else:
            return False
    except Exception as e:
        print(f"❌ Terjadi kesalahan saat OCR: {e}")
        return False




def IRIS():
    os.system("cls")
    a1  = r"+-------------------------------------------------------------------------------+"
    a2  = r"|                                                                               |"
    a3  = r"|  `7MMF'`7MM000Mq.  `7MMF' .M000bgd                                            |"
    a4  = r'|    MM    MM   `MM.   MM  ,MI    0Y                                            |'
    a5  = r'|    MM    MM   ,M9    MM  `MMb.          pd*"*b.  ,pP""Yq.   pd*"*b.  M******  |'
    a6  = r"|    MM    MMmmdM9     MM    `YMMNq.     (O)   j8 6W'    `Wb (O)   j8 .M        |"
    a7  = r"|    MM    MM  YM.     MM  .     `MM         ,;j9 8M      M8     ,;j9 |bMMAg.   |"
    a8  = r"|    MM    MM   `Mb.   MM  Mb     dM      ,-='    YA.    ,A9  ,-='         `Mb  |"
    a9  = r"|  .JMML..JMML. .JMM..JMML.P0Ybmmd0      Ammmmmmm  `Ybmmd9'  Ammmmmmm       jM  |"
    a10 = r"|                                                                     (O)  ,M9  |"
    a11 = r"|                                                                      6mmm9    |"
    a12 = r"|                                                                               |"
    a13 = r"+-------------------------------------------------------------------------------+"
    for line in [a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13]:
        print(line)
        time.sleep(0.2)
    print("+------------------------------------------------------+")
    print(" DIVISI INOVASI DAN RISET (IRIS) ROBOTECH TADULAKO 2025")
    print("+------------------------------------------------------+")
    print("\n")