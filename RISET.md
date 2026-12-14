---
title: "RATARO 2025: Sistem Robot Tari Humanoid 29-DOF, Motion Recorder & Kendali Pose Real-Time"
category: RATARO
year: "2025"
authors: "Qhiran (Ketua Divisi IRIS 2025), Tim Divisi KRSTI RATARO & Divisi IRIS Robotech Tadulako"
description: "Pengembangan sistem kendali hybrid 29 servo Dynamixel pada sepasang robot tari humanoid KRSTI (Bli Candra & Gek Lini), dilengkapi sistem perekaman gerak manual-ke-kode (Motion Recorder) dan kendali pose real-time berbasis MediaPipe Pose (Rataro Games)."
tags: [OpenCM9.04, Dynamixel, Humanoid Robot, MediaPipe, Computer Vision, Motion Capture, DipTrace PCB, KRSTI]
status: published
version: v1.0.0
cover: https://res.cloudinary.com/drbivi2n4/image/upload/v1769842496/20250603_094721_aoayg3.png
demo_url: ""
---

# RATARO 2025: Sistem Robot Tari Humanoid 29-DOF, Motion Recorder & Kendali Pose Real-Time

> Dokumen `RISET.md` ini dirancang khusus untuk ditampilkan pada portal **Inovasi & Riset UKM Robotech Tadulako** (terpisah dari `README.md` teknis di GitHub).

## 1. Latar Belakang & Tujuan

**Kontes Robot Seni Tari Indonesia (KRSTI)** menuntut robot humanoid mampu mengeksekusi koreografi tari tradisional secara presisi, luwes, stabil saat berpindah langkah, serta sinkron antara dua penari dan iringan musik. Pada siklus riset 2025, tim **Divisi KRSTI (RATARO)** bersama **Divisi Inovasi dan Riset (IRIS) UKM Robotech Tadulako** mengembangkan sistem kendali dan perangkat bantu untuk sepasang robot penari humanoid—**Bli Candra** (putra) dan **Gek Lini** (putri)—yang membawakan ragam gerak tari Nusantara/Bali (*Salam Pembuka*, *Papeson*, *Selendang*, *Jrinjing*, *Nguntep*, *Seledet*, *Jongsil*, dan manuver kaki penuh).

Selama pengembangan, terdapat tiga permasalahan teknis utama yang menjadi fokus riset ini:

1. **Kompleksitas Pemrograman Koreografi Manual**: Penulisan posisi sudut 28–29 servo secara manual ke dalam array firmware membutuhkan waktu sangat lama, sulit divisualisasikan, dan rentan menyebabkan benturan mekanik atau lonjakan torsi (*jerk*).
2. **Integrasi Aktuator Multi-Generasi & Konflik ID Bus**: Robot menggabungkan tiga seri servo Dynamixel yang berbeda (**MX-28** pada kaki, **AX-18A/MX** pada pinggang & bahu, serta **XL-320** pada lengan & kepala) yang menggunakan dua protokol berbeda (**Protocol 1.0** dan **Protocol 2.0**) serta sempat memiliki bentrok alamat **ID 16** antara servo kaki kiri terbawah dan servo pinggang.
3. **Kebutuhan Kendali Interaktif Berbasis Visi Komputer**: Untuk pameran, demonstrasi riset, dan pengujian gerak cepat, dibutuhkan sistem *teleoperation* ringan agar robot dapat menirukan gerak tubuh manusia secara *real-time* hanya dengan webcam standar.

### Tujuan Riset

- Merancang arsitektur kendali *hybrid* **29-DOF** yang mampu menggerakkan servo **Protocol 1.0** dan **Protocol 2.0** secara sinkron pada bus **1 Mbps** dengan interpolasi halus (`MotionPagePlay`).
- Membangun sistem **Motion Recorder (*teach-by-demonstration*)** yang membaca posisi fisik servo saat torsi dimatikan, memfilter gangguan komunikasi (`65535`), dan mengonversinya otomatis menjadi array kode siap unggah ke **OpenCM9.04**.
- Mengembangkan aplikasi **Rataro Games** berbasis **MediaPipe Pose (33 landmark)** untuk kendali *real-time* lengan dan leher robot melalui protokol serial biner berlatensi rendah (`115200 bps`).

---

## 2. Arsitektur Sistem

| Subsistem | Komponen / Stack | Keterangan |
| :--- | :--- | :--- |
| Kontrol Utama | **ROBOTIS OpenCM9.04** (Dual-Controller / Terpadu) | OpenCM depan untuk badan atas, OpenCM belakang untuk kaki, atau mode terpadu 29-DOF (`1 Mbps`) |
| Aktuator Kaki (12-DOF) | **12× Dynamixel MX-28** (`ID 5–16`) | Protocol 1.0 (`DXL_PACKET_TYPE1`), reg. posisi `36`, torsi tinggi untuk tumpuan & langkah |
| Aktuator Badan (4-DOF) | **Dynamixel AX-18A / MX** (`ID 1, 17, 18, 19`) | Protocol 1.0 (`DXL_PACKET_TYPE1`), reg. posisi `36`, pinggang (`1, 17`) & pangkal bahu (`18, 19`) |
| Aktuator Lengan & Kepala (13-DOF) | **13× Dynamixel XL-320** (`ID 20–32`) | Protocol 2.0 (`DXL_PACKET_TYPE2`), reg. posisi `37`, lengan kiri/kanan (`20–29`) & leher 3-axis (`30–32`) |
| Distribusi Daya & PCB | **PCB Custom DipTrace** (`pcb tari/pcb tari.dip`) | Integrasi jalur data bus half-duplex & distribusi daya multi-tegangan servo |
| Komunikasi Panggung & PC | Bluetooth Serial (`Serial2/3` @ `38400 bps`) & `SerialUSB` | Trigger koreografi panggung, streaming CSV perekaman (`9600 bps`), dan paket biner visi (`115200 bps`) |
| Sensor & Visi Komputer | Webcam RGB + **MediaPipe Pose** (33 landmark) | Estimasi sudut sendi tubuh manusia secara *real-time* pada PC |
| Firmware & Software | **C/C++ (ROBOTIS OpenCM IDE / Arduino)**, **Python 3.10**, OpenCV, Pygame, PySerial | Firmware koreografi, Motion Recorder GUI, dan aplikasi desktop **Rataro Games** |

### Pemetaan 29 Servo Dynamixel (Full Body)

| Zona Tubuh | Daftar ID Servo | Jenis Servo | Protokol |
| :--- | :--- | :--- | :--- |
| **Kaki Kanan** | `5, 7, 9, 11, 13, 15` | MX-28 | Protocol 1.0 |
| **Kaki Kiri** | `6, 8, 10, 12, 14, 16` | MX-28 | Protocol 1.0 |
| **Pinggang & Bahu** | `1` *(eks ID 16)*, `17` (Pinggang), `18` (Bahu Kiri), `19` (Bahu Kanan) | AX-18A / MX | Protocol 1.0 |
| **Tangan Kiri** | `20, 22, 24, 26, 28` | XL-320 | Protocol 2.0 |
| **Tangan Kanan** | `21, 23, 25, 27, 29` | XL-320 | Protocol 2.0 |
| **Leher & Kepala** | `30` (Yaw/Putar), `31` (Roll/Miring), `32` (Pitch/Angguk) | XL-320 | Protocol 2.0 |

---

## 3. Metode & Implementasi

### 3.1 Resolusi Konflik ID & Interpolasi Gerak Hybrid (`MotionPagePlay`)

Pada observasi awal perangkat keras, ditemukan bahwa servo kaki kiri terbawah dan servo pinggang berbagi **ID 16**. Konflik diselesaikan dengan memprogram ulang EEPROM register `3` pada servo pinggang AX-18A menjadi **ID 1** (`Setel_Ulang_Id_AX18a.ino`).

Untuk menghasilkan transisi pose yang halus pada 29 servo lintas dua protokol, firmware membagi payload menjadi dua tabel sinkronisasi—`SyncPage2` (16 servo Protocol 1.0, 48 byte) dan `SyncPage1` (13 servo Protocol 2.0, 39 byte)—lalu melakukan interpolasi linier bertahap dari `PrevGoalPos` menuju `wGoalPos`:

```cpp
// Cuplikan inti interpolasi hybrid 29-DOF (motionPagePlay.ino)
void MotionPagePlay(word *wGoalPos, word wTimeMill, word wPauseTime) {
  if (wPauseTime > 0) delay(wPauseTime);
  word wNumOfStep = wTimeMill / 29;

  for (word wCount = 0; wCount < wNumOfStep; wCount++) {
    for (int i = 0; i < 29; i++) {
      if (wGoalPos[i] > PrevGoalPos[i])
        GoalPos[i] = PrevGoalPos[i] + (wGoalPos[i] - PrevGoalPos[i]) * wCount / wNumOfStep;
      else
        GoalPos[i] = PrevGoalPos[i] - (PrevGoalPos[i] - wGoalPos[i]) * wCount / wNumOfStep;
    }

    int idx = 0;
    for (int j = 1; j <= 48; j += 3) SyncPage2[j] = GoalPos[idx++]; // MX-28 & AX-18A (Protocol 1.0)
    for (int j = 1; j <= 39; j += 3) SyncPage1[j] = GoalPos[idx++]; // XL-320 (Protocol 2.0)

    Dxl2.setPacketType(DXL_PACKET_TYPE1);
    Dxl1.setPacketType(DXL_PACKET_TYPE2);
    Dxl2.syncWrite(30, 2, SyncPage2, 48);
    Dxl1.syncWrite(30, 2, SyncPage1, 39);
  }

  for (int i = 0; i < 29; i++) PrevGoalPos[i] = wGoalPos[i];
}
```

### 3.2 Sistem Perekaman Gerak Manual-ke-Kode (*Motion Recorder*)

Saat mode perekaman aktif, OpenCM9.04 menonaktifkan torsi seluruh servo (`writeByte(id, 24, 0)`) dan mengirim posisi aktual seluruh 29 sendi secara periodik (tiap `50 ms`) via `SerialUSB` (`9600 bps`). Sisi Python (`Program Perekaman Full Body KAKI TANGAN2`) menampilkan dasbor pemantauan OpenCV real-time, menyaring error baca bus (`65535`) dengan mempertahankan nilai valid terakhir, serta hanya mencatat frame baru ketika perubahan sudut melebihi ambang batas (`Δ ≥ 10` unit) agar memori flash OpenCM tetap hemat. Hasil rekaman otomatis ditulis sebagai array `const word <nama_gerakan>[][29]` dan disuntikkan via macro `SET_UJI_FRAME(...)` ke sketch pemutar uji.

### 3.3 Kendali Pose Real-Time Berbasis MediaPipe (`Rataro Games`)

Aplikasi **Rataro Games** (`Project/Rataro Games`) mengekstraksi 33 titik landmark tubuh dari webcam menggunakan **MediaPipe Pose**, menghitung sudut sendi bahu, siku, dan pergelangan tangan secara vektor 2D (`atan2`), serta menormalisasi orientasi yaw (hidung terhadap titik tengah bahu) dan pitch (mulut terhadap bahu) untuk menggerakkan kepala robot:

```python
# Perhitungan sudut sendi & pengemasan paket serial (proses1.py & main.py)
import math
import struct
import numpy as np

def calculate_angle(a, b, c) -> float:
    a, b, c = np.array(a), np.array(b), np.array(c)
    radians = math.atan2(c[1] - b[1], c[0] - b[0]) - math.atan2(a[1] - b[1], a[0] - b[0])
    angle = abs(radians * 180.0 / math.pi)
    return 360.0 - angle if angle > 180.0 else angle

# Pengiriman 16 kanal sudut sebagai paket biner 32-byte big-endian (@ 115200 bps)
# Indeks utama: [0] leher yaw, [1] leher pitch, [5..7] lengan kanan, [8..10] lengan kiri
packed_data = struct.pack(">16h", *(int(val) for val in servo))
arduino.write(packed_data)
```

Di sisi OpenCM9.04 (`Tes_Tari_10_Rataro_games4.ino`), paket 32 byte direkonstruksi kembali ke array `int16_t servo[16]` dan dipetakan (`map()`) ke batas gerak aman masing-masing servo XL-320 agar lengan dan kepala robot bergerak responsif tanpa melampaui batas mekanik.

---

## 4. Hasil Pengujian

- [x] **Desain & Validasi PCB Custom**: Layout PCB distribusi bus Dynamixel dan catu daya selesai dirancang pada DipTrace (`pcb tari/pcb tari.dip`).
- [x] **Resolusi Konflik ID & Kalibrasi 3 Jenis Servo**: Konflik ID `16` berhasil dipindahkan ke ID `1`, dan pembacaan/pengendalian simultan MX-28, AX-18A, serta XL-320 pada `1 Mbps` terverifikasi stabil.
- [x] **Pengujian Motion Recorder 17-DOF & 29-DOF**: Perekaman pose manual (*Full Body KAKI TANGAN2* & *Full3_Perbaikan*) berhasil membangkitkan array frame dan memutarnya kembali pada robot fisik tanpa lonjakan awal (`PrevGoalPos` diinisialisasi dari frame `[0]`).
- [x] **Validasi Firmware Koreografi Nasional**: Rangkaian babak tari lengkap untuk penari putra (**Bli Candra**) dan penari putri (**Gek Lini**) berjalan dengan pemicu sinkronisasi Bluetooth `38400 bps`.
- [x] **Pengujian Kendali Real-Time Rataro Games**: Deteksi 33 landmark MediaPipe Pose pada Python 3.10 + `numpy 1.26.4` berhasil menggerakkan lengan kanan, lengan kiri, dan leher robot secara *real-time* melalui paket biner `32 byte` (`115200 bps`), dengan pemilihan port COM interaktif langsung di layar.
- [ ] **Pengembangan Lanjutan (Closed-Loop Balance)**: Integrasi sensor IMU 9-Axis untuk kompensasi kemiringan badan otomatis saat robot berjalan di lantai panggung yang tidak rata.

### Catatan Temuan Riset

- **Stabilitas Upload Firmware pada Motion Recorder**: Versi awal (`Full` & `Full3_Perbaikan`) menggunakan otomatisasi jendela `uiautomation` + OCR (`pytesseract`) yang sensitif terhadap perubahan judul jendela/resolusi layar; pada versi final (`Full Body KAKI TANGAN2`), alur disederhanakan menjadi peluncuran terpandu ke ROBOTIS IDE sehingga jauh lebih andal di berbagai laptop.
- **Kompatibilitas Ekosistem Python**: Penggunaan `mediapipe==0.10.21` memerlukan lingkungan **Python 3.10** dengan penguncian `numpy < 2.0` dan `protobuf < 5.0` agar tidak terjadi kegagalan impor biner pada Windows.

---

## 5. Dokumentasi & Media

![Robot Tari RATARO ROBOTECH Tadulako 2025](https://res.cloudinary.com/drbivi2n4/image/upload/v1769842496/20250603_094721_aoayg3.png)

![Sepasang Robot Tari RATARO — Gek Lini dan Bli Candra](./dokumentasi/DSC_0051.JPG)

![Pengujian Pelacakan Pose Real-Time MediaPipe — Rataro Games](./dokumentasi/Screenshot%202025-10-28%20121633.png)

**Arsip Media Pendukung di Repositori:**
- **Logo & Identitas RATARO**: `./RATARO.png` & `./dokumentasi/rataro.png`
- **Video Pengujian Robot**: `./dokumentasi/2025-11-04 pukul 11.03.mp4` dan `./dokumentasi/Video WhatsApp 2025-07-20 pukul 22.18.49_0814b5af.mp4`
- **Catatan Riset Servo & Topologi OpenCM**: `./dokumentasi/1.png`, `./dokumentasi/2.png`, dan rekaman audio lapangan pada `./dokumentasi/Audio/`

---

## 6. Tim & Referensi

- **Divisi:** RATARO (KRSTI) & Divisi Inovasi dan Riset (IRIS)
- **Tim Peneliti:** Qhiran *(Ketua Divisi IRIS 2025)* bersama Tim Divisi KRSTI RATARO & Divisi IRIS UKM Robotech Tadulako
- **Laboratorium:** Sekretariat UKM Robotech Tadulako, Universitas Tadulako, Palu
- **Dokumentasi Teknis Repositori:** [`README.md`](./README.md) · [`CHANGELOG.md`](./CHANGELOG.md) · [`CONTRIBUTING.md`](./CONTRIBUTING.md)
- **Referensi Teknis:**
  - ROBOTIS e-Manual — *OpenCM9.04 Controller, Dynamixel MX-28, AX-18A & XL-320 (Protocol 1.0 / 2.0)*
  - Google AI Edge — *MediaPipe Pose Landmarker (33-Point 3D/2D Body Pose Estimation)*
  - Pedoman Kontes Robot Indonesia (KRI) — Divisi Kontes Robot Seni Tari Indonesia (KRSTI)
