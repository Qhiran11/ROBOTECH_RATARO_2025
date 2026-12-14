# Changelog — RATARO (KRSTI) ROBOTECH Tadulako

Seluruh perubahan penting pada repositori **RATARO (KRSTI)** didokumentasikan pada file ini.

---

## [Unreleased] — Standarisasi Repositori & Dokumentasi

### Added
- `README.md` lengkap meliputi arsitektur sistem, diagram alur, pemetaan 29 servo Dynamixel, panduan instalasi, protokol komunikasi serial, dan panduan troubleshooting.
- `.gitignore` komprehensif untuk Python (`.venv/`, `__pycache__/`), PyInstaller (`build/`, `dist/`, `*.spec`), distribusi `ROBOTIS/` IDE, arsip/binary (`*.exe`, `*.zip`, `*.rar`), serta file sementara (`tempCodeRunnerFile.*`, `@AutomationLog.txt`, `desktop.ini`, `.idea/`).
- `.gitattributes` untuk konsistensi line ending lintas OS, penandaan file biner, konfigurasi Git LFS, dan statistik bahasa GitHub Linguist.
- `LICENSE` (MIT License — ROBOTECH Tadulako 2025).
- `requirements.txt` terpadu untuk Python 3.10 (MediaPipe, OpenCV, PySerial, Pygame, dan utilitas Motion Recorder).
- `CONTRIBUTING.md`, `CHANGELOG.md`, `.editorconfig`, serta template Issue & Pull Request pada `.github/`.

---

## [2025.4] — Sistem Perekaman Full Body 29 Servo & Penyempurnaan

### Added
- Modul `Program Perekaman Full Body KAKI TANGAN` dan `Program Perekaman Full Body KAKI TANGAN2` dengan dukungan penuh **29 servo** (12 MX-28 kaki + 4 AX-18A/MX pinggang & bahu + 13 XL-320 tangan & kepala).
- Modul tampilan terpisah `CORE/canvas.py` dengan dashboard monitoring OpenCV real-time, watermark logo IRIS/RATARO/ROBOTECH, dan filter error pembacaan `65535`.
- Skrip perbaikan `Program Perekaman Full3_Perbaikan` untuk perekaman dan playback badan atas (17 servo) dengan injeksi macro `SET_UJI_FRAME` otomatis ke `main_Logic.ino`.

### Fixed
- Konflik ID servo kaki kiri paling bawah (`ID 16`) dengan servo pinggang diselesaikan dengan memindahkan ID servo pinggang menjadi `ID 1` (`Arduino/Tes_Tari_1_Basic_control/Setel_Ulang_Id_AX18a.ino`).
- Sinkronisasi dua protokol Dynamixel (Protocol 1.0 `SyncPage2` dan Protocol 2.0 `SyncPage1`) pada `motionPagePlay.ino`.

---

## [2025.3] — Rataro Games (Kendali Real-Time MediaPipe Pose)

### Added
- Aplikasi desktop interaktif `Project/Rataro Games` (pengembangan dari `Project/Robot Tari For Fun` dan riset `python tari/Media Pipe/media pipe tari 1..15.py`).
- Pelacakan 33 landmark tubuh manusia secara real-time menggunakan **MediaPipe Pose** dan konversi sudut sendi (leher yaw/pitch, bahu, siku, pergelangan tangan kiri & kanan) ke paket biner 32-byte big-endian (`>16h`) @ `115200 bps`.
- Firmware penerima serial pada OpenCM9.04 (`Arduino/Tes_Tari_10_Rataro_games1` hingga `Tes_Tari_10_Rataro_games4`).
- Splash screen Pygame dan konfigurasi port COM dinamis langsung dari jendela aplikasi.

---

## [2025.2] — Firmware Nasional Robot Tari (Bli Candra & Gek Lini) & PCB

### Added
- Firmware koreografi lengkap robot putra (`COWO/COWO.ino`, `Tangan_Bli_candra_nasional_REV_FIX/`) dan robot putri (`cewe/cewe.ino`, `Tangan_Gek_Lini_nasional_Rev2_FIX2/`) dengan 28 servo dan sinkronisasi Bluetooth `Serial2`/`Serial3` (`38400 bps`).
- Revisi koreografi dan backup versi asli pada `Fixing/` dan `Original Program/`, serta purwarupa refaktorisasi berbasis playlist array (`example1.ino`).
- Desain papan sirkuit kustom DipTrace pada `pcb tari/pcb tari.dip`.

---

## [2025.1] — Riset Dasar & Kalibrasi Servo OpenCM9.04

### Added
- Seri eksperimen bertahap `Arduino/Tes_Tari_1_Basic_control` hingga `Arduino/Tes_Tari_12_Upper_Body_control`:
  - Kontrol dan pembacaan posisi dasar MX-28, AX-18A, dan XL-320.
  - Utilitas perubahan ID Dynamixel AX-18A.
  - Uji gerak serentak 12 servo kaki MX-28 dan interpolasi `MotionPagePlay` upper body.
- Prototipe awal perekaman gerak Python (`python tari/program perekaman/`).
