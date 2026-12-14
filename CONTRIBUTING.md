# Panduan Kontribusi — RATARO (KRSTI) ROBOTECH Tadulako

Terima kasih telah berkontribusi pada pengembangan **RATARO (Robot Tari Humanoid)** — Divisi KRSTI & Divisi Inovasi dan Riset (IRIS), **ROBOTECH Tadulako** (Universitas Tadulako).

Panduan ini dibuat agar setiap perubahan firmware, koreografi, skrip Python, maupun desain PCB terdokumentasi rapi, aman saat diuji ke robot fisik, dan menjaga repositori tetap ringan.

---

## 1. Alur Kerja Git

1. **Sinkronisasi branch terbaru** sebelum mulai bekerja:
   ```bash
   git pull origin main
   ```
2. **Buat branch baru** sesuai jenis pekerjaan:
   - `feat/<nama-fitur>` — fitur baru (contoh: `feat/rekam-29-servo`)
   - `fix/<nama-perbaikan>` — perbaikan bug/koreografi (contoh: `fix/kalibrasi-kaki-cowo`)
   - `chore/<nama-tugas>` — pembersihan repo, dokumentasi, atau konfigurasi
   - `docs/<nama-dok>` — pembaruan dokumentasi
3. **Gunakan pesan commit yang deskriptif**:
   ```text
   feat(recorder): tambah validasi error 65535 untuk 29 servo full body
   fix(firmware): perbaiki sudut kaki kanan robot Bli Candra pada gerakan papeson
   docs(readme): lengkapi tabel pemetaan ID servo MX-28, AX-18A, dan XL-320
   ```
4. **Buat Pull Request (PR)** dengan mengisi checklist pada `.github/PULL_REQUEST_TEMPLATE.md`.

---

## 2. Kebersihan Repositori (Wajib Diperhatikan)

Agar repositori Git tidak membengkak (sebelumnya > 2 GB akibat file tergenerate), **JANGAN** mem-force-add file berikut ke Git:

- Virtual environment Python (`.venv/`, `venv/`)
- Cache & hasil build (`__pycache__/`, `build/`, `dist/`, `*.pyc`, `*.spec`)
- Folder instalasi pihak ketiga (`ROBOTIS/`, `ROBOTIS.zip`, `Dynamixel2Arduino-master.zip`)
- File executable hasil build (`*.exe`, `*.dll`) — distribusikan melalui **GitHub Releases**
- File sementara editor/OS (`tempCodeRunnerFile.py`, `@AutomationLog.txt`, `desktop.ini`, `.idea/`)

Jika ingin menyimpan dokumentasi video/audio besar (`.mp4`, `.opus`), pastikan **Git LFS** sudah terpasang (`git lfs install`).

---

## 3. Checklist Keselamatan Uji Robot Fisik

Sebelum mengunggah (upload) firmware baru atau menjalankan kontrol real-time ke robot fisik:

- [ ] **Verifikasi ID Servo**: Pastikan tidak ada bentrok ID (terutama servo kaki kiri ID `16` vs servo pinggang yang telah diubah ke ID `1`).
- [ ] **Verifikasi Protokol Dynamixel**:
  - `DXL_PACKET_TYPE1` (Protocol 1.0) untuk **MX-28** (ID `5–16`) dan **AX-18A/MX** (ID `1, 17, 18, 19`).
  - `DXL_PACKET_TYPE2` (Protocol 2.0) untuk **XL-320** (ID `20–32`).
- [ ] **Posisi Aman Awal (`PrevGoalPos`)**: Pastikan inisialisasi posisi awal sudah membaca atau menetapkan pose aman (`posready` / frame `[0]`) agar servo tidak menyentak (jerk) dari sudut `0`.
- [ ] **Topang Robot Saat Uji Pertama**: Gunakan penyangga/tali pengaman saat menguji gerakan kaki baru atau mode **Rataro Games** berbasis kamera.
- [ ] **Cek Tegangan Baterai & Arus**: Pastikan suplai daya sesuai spesifikasi servo (11.1V–12V untuk MX-28/AX-18A dan regulator 7.4V untuk XL-320) serta tombol emergency/cut-off mudah dijangkau.

---

## 4. Konvensi Penamaan

- **Nama array frame gerakan (`.ino`)**: Gunakan nama gerakan yang jelas tanpa spasi (contoh: `papeson_1`, `selendang_2`, `jongsil_1`).
- **Hindari path absolut lokal** di dalam skrip Python maupun `.spec` (misalnya `C:\Users\Nama\...`). Selalu gunakan `os.path.dirname(os.path.abspath(__file__))` atau `pathlib.Path`.
- **Simpan dependensi baru** di `requirements.txt` dengan batas versi yang kompatibel (perhatikan kompatibilitas `mediapipe` dengan `numpy<2` dan `protobuf<5`).
