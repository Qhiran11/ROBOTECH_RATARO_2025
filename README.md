<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="https://res.cloudinary.com/drbivi2n4/image/upload/v1770878699/RATARO_i4yxzw.webp" width="100%" alt="Logo RATARO ROBOTECH Tadulako" />
    </td>
    <td align="center" width="50%">
      <img src="https://res.cloudinary.com/drbivi2n4/image/upload/v1769842496/20250603_094721_aoayg3.png" width="100%" alt="Robot Tari RATARO ROBOTECH Tadulako 2025" />
    </td>
  </tr>
</table>

<div align="center">

# ROBOTECH_RATARO_2025 — RATARO (KRSTI)

**Humanoid Dancing Robot System — Divisi KRSTI (RATARO) & Divisi Inovasi dan Riset (IRIS)**  
**ROBOTECH Tadulako — Universitas Tadulako (2025)**

[![KRSTI 2025](https://img.shields.io/badge/Kompetisi-KRSTI%202025-blue.svg)](#tentang-proyek)
[![Controller](https://img.shields.io/badge/Controller-ROBOTIS%20OpenCM9.04-orange.svg)](#spesifikasi-hardware--pemetaan-servo)
[![Actuators](https://img.shields.io/badge/Dynamixel-MX--28%20%7C%20AX--18A%20%7C%20XL--320-red.svg)](#spesifikasi-hardware--pemetaan-servo)
[![Python](https://img.shields.io/badge/Python-3.10-3776AB.svg?logo=python&logoColor=white)](requirements.txt)
[![MediaPipe](https://img.shields.io/badge/Vision-MediaPipe%20Pose-0097A7.svg)](#c-menjalankan-rataro-games-kendali-kamera-mediapipe)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

</div>

---

## Daftar Isi

- [Tentang Proyek](#tentang-proyek)
- [Fitur Utama](#fitur-utama)
- [Arsitektur Sistem](#arsitektur-sistem)
- [Spesifikasi Hardware & Pemetaan Servo](#spesifikasi-hardware--pemetaan-servo)
- [Struktur Repositori](#struktur-repositori)
- [Prasyarat & Instalasi](#prasyarat--instalasi)
- [Panduan Penggunaan](#panduan-penggunaan)
- [Protokol Komunikasi Serial](#protokol-komunikasi-serial)
- [Pemecahan Masalah (Troubleshooting)](#pemecahan-masalah-troubleshooting)
- [Kontribusi & Keselamatan Uji](#kontribusi--keselamatan-uji)
- [Tim Pengembang & Lisensi](#tim-pengembang--lisensi)

---

## Tentang Proyek

**RATARO** adalah proyek pengembangan sepasang robot penari humanoid (**Bli Candra** / robot putra dan **Gek Lini** / robot putri) milik tim **ROBOTECH Tadulako** (Universitas Tadulako) untuk ajang **Kontes Robot Seni Tari Indonesia (KRSTI) 2025**, dikembangkan bersama **Divisi Inovasi dan Riset (IRIS)**.

Repositori ini menghimpun keseluruhan ekosistem pengembangan RATARO secara terpadu:

1. **Firmware Kompetisi KRSTI** untuk eksekusi koreografi tari tradisional Nusantara/Bali (seperti *Salam Pembuka*, *Papeson*, *Selendang*, *Jrinjing*, *Nguntep*, *Seledet*, *Jongsil*, dan manuver kaki penuh).
2. **Sistem Perekaman & Pengujian Gerak (Motion Recorder)** berbasis Python + OpenCV + OpenCM9.04 untuk merekam pose robot secara manual (*teach-by-demonstration*) dan memutarnya kembali melalui interpolasi halus `MotionPagePlay`.
3. **Rataro Games** — aplikasi interaktif berbasis **MediaPipe Pose** untuk mengendalikan gerakan lengan dan leher robot secara *real-time* mengikuti pose tubuh pengguna melalui webcam.
4. **Utilitas Kalibrasi Servo & Eksperimen OpenCM**, **Desain PCB Custom (DipTrace)**, serta **Dokumentasi Riset**.

---

## Fitur Utama

- **Kendali Hybrid 29 Servo Dynamixel (Dual Protocol)**: Mendukung komunikasi simultan **Protocol 1.0** (MX-28 & AX-18A) dan **Protocol 2.0** (XL-320) pada bus **1 Mbps** dengan perintah `syncWrite` dan interpolasi posisi `MotionPagePlay`.
- **Dual-Robot Choreography**: Firmware terpisah dan terkalibrasi untuk penari putra (`COWO` / `Tangan_Bli_candra_nasional_REV_FIX`) dan penari putri (`cewe` / `Tangan_Gek_Lini_nasional_Rev2_FIX2`) dengan sinkronisasi panggung via Bluetooth (`Serial2`/`Serial3` @ `38400 bps`).
- **Motion Capture-by-Hand (17 Servo & 29 Servo Full Body)**: Mematikan torsi servo, membaca posisi seluruh sendi secara *real-time* via `SerialUSB`, memfilter error baca `65535`, menampilkan dashboard OpenCV, dan otomatis menulis array frame `const word` ke sketch Arduino/OpenCM untuk langsung diuji.
- **Real-Time Pose Mirroring (`Rataro Games`)**: Menggunakan **MediaPipe Pose (33 landmark)** untuk menghitung sudut bahu, siku, pergelangan tangan, serta rotasi/anggukan leher dan mengirimkannya dalam paket biner 32 byte (`>16h`) ke OpenCM9.04.
- **Custom Power & Bus Distribution PCB**: Desain papan sirkuit kustom dalam format DipTrace (`pcb tari/pcb tari.dip`).

---

## Arsitektur Sistem

```mermaid
flowchart TD
    subgraph Mode1["1. Mode Kompetisi KRSTI"]
        BT["Trigger / Sinkronisasi Bluetooth<br/>(Serial2 / Serial3 @ 38400 bps)"]
        FW["Firmware Koreografi<br/>(cewe / COWO / Bli Candra / Gek Lini)"]
        BT --> FW
    end

    subgraph Mode2["2. Mode Perekaman Gerak (Motion Recorder)"]
        MAN["Gerak Manual Robot<br/>(Torsi Servo OFF)"]
        REC_INO["RataroArduino_MulaiRekaman_Body.ino<br/>(Baca Reg 36 / Reg 37)"]
        REC_PY["RataroPython_MulaiRekam_Body<br/>(OpenCV Dashboard + Filter 65535)"]
        PLAY_INO["RataroArduino_CobaHasilRekaman_Body.ino<br/>(Array Frame + MotionPagePlay)"]
        MAN --> REC_INO
        REC_INO -- "SerialUSB 9600 bps (CSV)" --> REC_PY
        REC_PY -- "Generate & Injeksi Frame" --> PLAY_INO
    end

    subgraph Mode3["3. Mode Interaktif (Rataro Games)"]
        CAM["Webcam + MediaPipe Pose<br/>(33 Landmark Tubuh)"]
        GAME_PY["Project/Rataro Games/main.py<br/>(Pygame + OpenCV + Sudut Sendi)"]
        GAME_INO["Tes_Tari_10_Rataro_games4.ino"]
        CAM --> GAME_PY
        GAME_PY -- "SerialUSB 115200 bps (Struct >16h / 32B)" --> GAME_INO
    end

    MCU["Controller: ROBOTIS OpenCM9.04<br/>(Dual OpenCM Depan-Badan / Belakang-Kaki atau Terpadu)"]
    BUS1["Dynamixel Bus 1 Mbps — Protocol 1.0<br/>12x MX-28 Kaki (ID 5-16) + 4x AX-18A/MX Badan (ID 1, 17-19)"]
    BUS2["Dynamixel Bus 1 Mbps — Protocol 2.0<br/>13x XL-320 Lengan & Kepala (ID 20-32)"]

    FW --> MCU
    PLAY_INO --> MCU
    GAME_INO --> MCU
    MCU --> BUS1
    MCU --> BUS2
```

---

## Spesifikasi Hardware & Pemetaan Servo

### Mikrokontroler & Topologi
- **Controller Utama**: **ROBOTIS OpenCM9.04** (konfigurasi *dual controller*: OpenCM depan mengontrol badan atas/pinggang–tangan–kepala, OpenCM belakang mengontrol kaki; serta dukungan integrasi 29 servo penuh pada modul perekaman terbaru).
- **Kecepatan Bus Dynamixel**: `1 Mbps` (`Dxl.begin(3)`).
- **Komunikasi Panggung**: Modul Bluetooth Serial (`Serial2` / `Serial3`, baudrate `38400 bps`) + tombol fisik start (`buttonpin` pada pin `13` / `15`).

### Peta Lengkap 29 Servo Dynamixel

| Bagian Tubuh | Model Servo | Protokol | Register Posisi (`Present Position`) | Daftar ID Servo | Jumlah |
| :--- | :--- | :--- | :---: | :--- | :---: |
| **Kaki Kanan** | Dynamixel MX-28 | Protocol 1.0 (`DXL_PACKET_TYPE1`) | `36` | `5, 7, 9, 11, 13, 15` | 6 |
| **Kaki Kiri** | Dynamixel MX-28 | Protocol 1.0 (`DXL_PACKET_TYPE1`) | `36` | `6, 8, 10, 12, 14, 16` | 6 |
| **Pinggang** | Dynamixel AX-18A | Protocol 1.0 (`DXL_PACKET_TYPE1`) | `36` | `1` *(eks ID 16)*, `17` | 2 |
| **Bahu (Kiri / Kanan)** | Dynamixel MX / AX | Protocol 1.0 (`DXL_PACKET_TYPE1`) | `36` | `18` (Kiri), `19` (Kanan) | 2 |
| **Tangan Kiri** | Dynamixel XL-320 | Protocol 2.0 (`DXL_PACKET_TYPE2`) | `37` | `20, 22, 24, 26, 28` | 5 |
| **Tangan Kanan** | Dynamixel XL-320 | Protocol 2.0 (`DXL_PACKET_TYPE2`) | `37` | `21, 23, 25, 27, 29` | 5 |
| **Leher & Kepala** | Dynamixel XL-320 | Protocol 2.0 (`DXL_PACKET_TYPE2`) | `37` | `30` (Putar/Yaw), `31` (Miring/Roll), `32` (Angguk/Pitch) | 3 |
| **Total** | **3 Jenis Dynamixel** | **Hybrid 1.0 & 2.0** | — | **ID `1`, `5–32`** | **29** |

> **Catatan Penting Resolusi Konflik ID (`16` -> `1`)**:  
> Pada konfigurasi awal robot (tercatat di `dokumentasi/1.png`), servo kaki kiri paling bawah dan servo pinggang sama-sama menggunakan **ID 16**. Saat integrasi *Full Body*, ID servo pinggang diubah dari `16` menjadi **`1`** menggunakan skrip [`Arduino/Tes_Tari_1_Basic_control/Setel_Ulang_Id_AX18a.ino`](Arduino/Tes_Tari_1_Basic_control/Setel_Ulang_Id_AX18a.ino). Sedangkan pada firmware kompetisi lama (`cewe.ino`, `COWO.ino`, `Tangan_*`), digunakan susunan 28 servo (`ID 5–32`).

---

## Struktur Repositori

```text
RATARO (KRSTI)/
├── cewe/                                    # Firmware utama robot putri (28 servo)
├── COWO/                                    # Firmware utama robot putra (28 servo)
├── Tangan_Bli_candra_nasional_REV_FIX/      # Koreografi badan atas & tangan Bli Candra (Nasional) + example1.ino
├── Tangan_Gek_Lini_nasional_Rev2_FIX2/      # Koreografi badan atas & tangan Gek Lini (Nasional)
├── Fixing/                                  # Revisi & perbaikan koreografi (cewe, COWO, Bli Candra)
├── Original Program/                        # Arsip cadangan firmware asli sebelum revisi
│
├── Program Perekaman Full Body KAKI TANGAN2/# [REKOMENDASI] Motion Recorder Full Body (29 servo, versi terbaru)
├── Program Perekaman Full3_Perbaikan/       # [REKOMENDASI] Motion Recorder Upper Body (17 servo, perbaikan stabil)
├── Program Perekaman Full Body KAKI TANGAN/ # Iterasi pertama Motion Recorder Full Body (29 servo)
├── Program Perekaman Full/                  # Iterasi awal Motion Recorder Upper Body (17 servo)
├── Program Perekaman Full2/                 # Iterasi penyederhanaan Motion Recorder Upper Body (17 servo)
│
├── Project/
│   ├── Rataro Games/                        # [FINAL] Aplikasi desktop Rataro Games (MediaPipe + Pygame + OpenCV)
│   └── Robot Tari For Fun/                  # Iterasi awal aplikasi desktop Rataro Games
├── python tari/
│   ├── Media Pipe/                          # Prototipe eksperimen MediaPipe Pose (media pipe tari 1..15.py & Main Program.py)
│   └── program perekaman/                   # Prototipe awal skrip perekaman serial Python
│
├── Arduino/
│   ├── Tes_Tari_1_Basic_control/            # Uji dasar AX-18A, MX-28, XL-320 & utilitas ganti ID AX-18A
│   ├── Tes_Tari_2/ ... Tes_Tari_9/          # Eksperimen kontrol & pembacaan sudut tiap tipe servo
│   ├── Tes_Tari_10_Rataro_games1..4/        # Firmware OpenCM penerima data Rataro Games (terbaru: games4)
│   ├── Tes_Tari_11_control_MX28_12_servo/   # Uji gerak 12 servo kaki MX-28
│   └── Tes_Tari_12_Upper_Body_control/      # Uji interpolasi MotionPagePlay 17 servo badan atas
│
├── pcb tari/
│   └── pcb tari.dip                         # Desain PCB kustom (format DipTrace PCB Layout)
├── dokumentasi/                             # Foto robot, catatan riset servo, screenshot, video & audio
├── app/                                     # Folder output rilis lokal (file .exe didistribusikan via GitHub Releases)
├── .github/                                 # Template Issue & Pull Request GitHub
├── .editorconfig                            # Standar format editor lintas IDE
├── .gitattributes                           # Konfigurasi line-ending, binary, Git LFS & Linguist
├── .gitignore                               # Pengecualian .venv, cache, build, ROBOTIS IDE & arsip besar
├── CHANGELOG.md                             # Riwayat evolusi pengembangan proyek
├── CONTRIBUTING.md                          # Panduan kontribusi & checklist keselamatan robot fisik
├── LICENSE                                  # Lisensi MIT (ROBOTECH Tadulako 2025)
├── requirements.txt                         # Daftar dependensi Python 3.10
└── README.md                                # Dokumentasi utama proyek
```

### Direktori Aktif yang Direkomendasikan

Karena repositori ini juga menyimpan arsip iterasi riset agar jejak pengembangan terdokumentasi, gunakan direktori berikut sebagai acuan utama:

| Kebutuhan | Direktori / File Utama |
| :--- | :--- |
| **Koreografi Kompetisi Putri (Gek Lini)** | `cewe/cewe.ino` & `Tangan_Gek_Lini_nasional_Rev2_FIX2/Tangan_Gek_Lini_nasional_Rev2_FIX2.ino` |
| **Koreografi Kompetisi Putra (Bli Candra)** | `COWO/COWO.ino` & `Fixing/Tangan_Bli_candra_nasional_REV_FIX/Tangan_Bli_candra_nasional_REV_FIX.ino` |
| **Rekam & Uji Gerak Full Body (29 Servo)** | `Program Perekaman Full Body KAKI TANGAN2/` |
| **Rekam & Uji Gerak Upper Body (17 Servo)** | `Program Perekaman Full3_Perbaikan/` |
| **Aplikasi Interaktif Rataro Games (PC)** | `Project/Rataro Games/main.py` |
| **Firmware Penerima Rataro Games (OpenCM)** | `Arduino/Tes_Tari_10_Rataro_games4/Tes_Tari_10_Rataro_games4.ino` |
| **Desain PCB** | `pcb tari/pcb tari.dip` |

---

## Prasyarat & Instalasi

### 1. Lingkungan Firmware (OpenCM9.04)

Pilih sesuai sketch yang ingin diunggah:

- **ROBOTIS OpenCM IDE v1.0.4** *(wajib untuk sketch yang menggunakan API legacy `Dynamixel Dxl(1)` dan `MotionPagePlay`, termasuk seluruh firmware kompetisi & Motion Recorder)*.
  - Unduh dari halaman resmi ROBOTIS e-Manual / arsip OpenCM IDE.
  - Jika menggunakan peluncur otomatis pada `Program Perekaman Full*`, letakkan ekstraksi `ROBOTIS_OpenCM.exe` ke dalam subfolder `ROBOTIS/` di folder perekaman yang dipakai *(folder `ROBOTIS/` sengaja di-ignore dari Git agar repositori tetap ringan)*.
- **Arduino IDE 2.3.x** *(opsional untuk eksperimen berbasis `Dynamixel2Arduino`)*:
  - Tambahkan Board Manager **OpenCM9.04** dari ROBOTIS.
  - Pasang pustaka `Dynamixel2Arduino` (`0.8.1`) dan `DynamixelShield` (`0.2.6`).

### 2. Lingkungan Python (Windows — Python 3.10)

> **Penting**: **MediaPipe `0.10.21`** bekerja paling stabil pada **Python 3.10.x** dengan **`numpy < 2.0`** dan **`protobuf < 5.0`** (sudah dikunci di `requirements.txt`).

```powershell
# 1. Buat virtual environment dengan Python 3.10
py -3.10 -m venv .venv

# 2. Aktifkan virtual environment (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# 3. Perbarui pip dan pasang seluruh dependensi
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Prasyarat Tambahan (Opsional)

- **Tesseract OCR** *(hanya dibutuhkan jika menggunakan fitur deteksi otomatis selesai upload via `pytesseract` pada `CORE/canvas.py` atau varian perekam lama)*: pasang [Tesseract OCR untuk Windows](https://github.com/UB-Mannheim/tesseract/wiki) dan tambahkan ke `PATH`.
- **DipTrace**: untuk membuka atau memodifikasi file desain PCB `pcb tari/pcb tari.dip`.
- **Git LFS**: jalankan `git lfs install` jika ingin menarik (*pull*) berkas dokumentasi video/audio besar (`.mp4`, `.opus`).

---

## Panduan Penggunaan

### A. Mengunggah Firmware Kompetisi (KRSTI)

1. Hubungkan board **OpenCM9.04** ke PC melalui kabel Micro-USB dan pastikan driver serial terdeteksi (misal `COMx`).
2. Buka **ROBOTIS OpenCM IDE**, pilih board **OpenCM9.04** dan port COM yang sesuai.
3. Buka sketch target (misal `cewe/cewe.ino`, `COWO/COWO.ino`, atau `Tangan_Gek_Lini_nasional_Rev2_FIX2/Tangan_Gek_Lini_nasional_Rev2_FIX2.ino`).
4. Pastikan baterai robot terpasang dengan tegangan stabil dan topang robot sebelum klik **Upload**.
5. Setelah selesai, robot akan bergerak ke posisi `posready` dan menunggu sinyal pemicu via Bluetooth (`Serial2` @ `38400 bps`) atau tombol fisik.

### B. Perekaman & Pemutaran Gerak (Motion Recorder)

#### 1. Merekam Gerakan Baru (Full Body 29 Servo)
```powershell
cd "Program Perekaman Full Body KAKI TANGAN2"
python RataroPython_MulaiRekam_Body1.py
```
Alur kerja:
1. Skrip akan membantu membuka `RataroArduino_MulaiRekaman_Body.ino` di ROBOTIS IDE — unggah sketch ini ke OpenCM9.04 (torsi semua 29 servo otomatis dimatikan agar sendi dapat digerakkan dengan tangan).
2. Pilih port COM yang terdeteksi pada terminal.
3. Jendela **OpenCV Monitoring Dashboard** akan muncul menampilkan sudut seluruh 29 servo secara *real-time*.
4. Gunakan kontrol keyboard berikut:
   - **`Z`** : Mulai merekam perubahan sudut (otomatis menyimpan frame baru setiap ada perubahan sudut ≥ 10 unit dan mengabaikan pembacaan error `65535`).
   - **`X`** : Hentikan perekaman dan simpan array gerakan (`const word <nama_gerakan>[][29]`) ke `RataroArduino_CobaHasilRekaman_Body.ino`.
   - **`Delete`** : Bersihkan tampilan terminal.
   - **`Q`** : Keluar dari program.

#### 2. Memutar & Menguji Hasil Rekaman
```powershell
cd "Program Perekaman Full Body KAKI TANGAN2"
python RataroPython_CobaHasilRekaman.py
```
Pilih nomor urutan nama gerakan yang tersedia; skrip akan memperbarui macro `SET_UJI_FRAME(...)` pada `RataroArduino_CobaHasilRekaman_Body/main_Logic.ino` lalu membuka ROBOTIS IDE untuk diunggah ke OpenCM9.04.

*(Untuk mode 17 servo badan atas saja, jalankan prosedur yang sama dari folder `Program Perekaman Full3_Perbaikan/`.)*

### C. Menjalankan Rataro Games (Kendali Kamera MediaPipe)

1. Unggah firmware penerima [`Arduino/Tes_Tari_10_Rataro_games4/Tes_Tari_10_Rataro_games4.ino`](Arduino/Tes_Tari_10_Rataro_games4/Tes_Tari_10_Rataro_games4.ino) ke board OpenCM9.04.
2. Jalankan aplikasi Python:
   ```powershell
   cd "Project/Rataro Games"
   python main.py
   ```
   *(Opsional: tambahkan `-v path/ke/video.mp4` untuk uji menggunakan rekaman video tanpa webcam.)*
3. Setelah animasi pembuka **Pygame**, jendela OpenCV akan terbuka menampilkan 33 landmark **MediaPipe Pose** dan sudut sendi:
   - Jika OpenCM belum terhubung otomatis (default `COM27`), ketik nama port langsung di jendela aplikasi (misal `COM5`) lalu tekan **`Enter`**.
   - **Tekan & tahan tombol `S`** untuk mengirimkan sudut sendi (leher, bahu, siku, dan pergelangan tangan kiri/kanan) secara *real-time* ke robot.
   - Tekan **`Q`** atau ketik **`quit`** lalu **`Enter`** untuk keluar.

### D. Membangun Executable Windows (`.exe`) — Opsional

Jika ingin mengemas `Project/Rataro Games` menjadi `.exe` standalone untuk pameran/demo (untuk diunggah ke **GitHub Releases**):

```powershell
pip install pyinstaller>=6.14.2
cd "Project/Rataro Games"
pyinstaller --onefile --windowed --name "Rataro Games" --icon "..\..\RATARO.ico" --add-data "consola.ttf;." --collect-data mediapipe main.py
```

---

## Protokol Komunikasi Serial

| Mode Operasi | Antarmuka | Baudrate | Format Payload | Keterangan |
| :--- | :--- | :---: | :--- | :--- |
| **Kompetisi KRSTI** | `Serial2` / `Serial3` (Bluetooth) | `38400 bps` | 1-byte command (`data = 1, 2, 3, ...`) | Memicu transisi babak koreografi sesuai state `counter` |
| **Motion Recorder** | `SerialUSB` (OpenCM -> PC) | `9600 bps` | CSV teks ASCII: `p0, p1, ..., pN\r\n` | `N = 16` (17 servo upper body) atau `N = 28` (29 servo full body); nilai `65535` = error baca |
| **Rataro Games** | `SerialUSB` (PC -> OpenCM) | `115200 bps` | 32-byte biner big-endian (`struct.pack('>16h', *servo)`) | 16 nilai `int16_t`: `[0]` leher yaw, `[1]` leher pitch, `[5]` pergelangan kanan, `[6]` bahu kanan, `[7]` siku kanan, `[8]` bahu kiri, `[9]` siku kiri, `[10]` pergelangan kiri |

---

## Pemecahan Masalah (Troubleshooting)

| Gejala | Penyebab Umum | Solusi |
| :--- | :--- | :--- |
| **Nilai servo terbaca `65535`** | Kabel servo longgar, tegangan drop, atau ketidakcocokan protokol (Protocol 1.0 vs 2.0) | Periksa koneksi daisy-chain & suplai daya. Pastikan ID `1, 5–19` dibaca via `DXL_PACKET_TYPE1` (reg `36`) dan ID `20–32` via `DXL_PACKET_TYPE2` (reg `37`). |
| **Kaki kiri bawah & pinggang bergerak bersamaan** | Konflik ID servo `16` pada kedua servo | Lepas salah satu servo, lalu ubah ID servo pinggang dari `16` ke `1` menggunakan `Arduino/Tes_Tari_1_Basic_control/Setel_Ulang_Id_AX18a.ino`. |
| **Gagal terhubung ke port `COM21` / `COM27`** | Nomor port COM berbeda di setiap PC Windows | Cek Device Manager -> *Ports (COM & LPT)*. Pada Motion Recorder pilih nomor port dari daftar interaktif; pada Rataro Games ketik `COMx` lalu tekan `Enter`. |
| **`ImportError` / konflik `numpy` saat menjalankan MediaPipe** | Menggunakan Python ≥ 3.12 atau `numpy >= 2.0` | Gunakan **Python 3.10** dan pasang paket dari `requirements.txt` (`numpy<2`, `mediapipe==0.10.21`, `protobuf<5`). |
| **Error `keyboard` memerlukan hak akses / tidak merespons** | Pembatasan hook keyboard OS | Jalankan terminal dengan hak akses yang sesuai (di Windows jalankan normal/Administrator; di Linux perlu akses input/root). |
| **File `.exe` atau `.zip` hanya ~134 byte dan tidak bisa dibuka** | File tersebut adalah pointer **Git LFS** atau sengaja tidak disimpan di Git | Bangun ulang dari source code (lihat bagian [Panduan Penggunaan](#panduan-penggunaan)), jalankan `git lfs pull`, atau unduh binary dari **GitHub Releases**. |

---

## Kontribusi & Keselamatan Uji

Silakan baca [`CONTRIBUTING.md`](CONTRIBUTING.md) untuk alur kerja branch/PR, aturan kebersihan repositori, dan **checklist keselamatan uji robot fisik** sebelum menyalakan servo. Riwayat perkembangan versi tercatat di [`CHANGELOG.md`](CHANGELOG.md).

---

## Tim Pengembang & Lisensi

Dikembangkan oleh:

- **Divisi KRSTI (RATARO)** — ROBOTECH Tadulako
- **Divisi Inovasi dan Riset (IRIS)** — ROBOTECH Tadulako 2025 *(Ketua Divisi IRIS 2025: Qhiran & Tim)*
- **Universitas Tadulako**, Palu, Sulawesi Tengah

Proyek ini dilisensikan di bawah **MIT License** — lihat berkas [`LICENSE`](LICENSE) untuk detail selengkapnya.
