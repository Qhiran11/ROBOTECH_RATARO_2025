## Ringkasan Perubahan
Jelaskan secara singkat perubahan yang dilakukan pada Pull Request ini.

## Jenis Perubahan
- [ ] Perbaikan bug (`fix`)
- [ ] Fitur atau koreografi baru (`feat`)
- [ ] Refaktorisasi kode (`refactor`)
- [ ] Pembaruan dokumentasi (`docs`)
- [ ] Pemeliharaan / konfigurasi repositori (`chore`)

## Modul yang Diubah
- (sebutkan folder/file utama yang dimodifikasi)

## Checklist Verifikasi
- [ ] Tidak ada file `.venv/`, `__pycache__/`, `build/`, `dist/`, `ROBOTIS/`, atau `tempCodeRunnerFile.py` yang ikut ter-commit.
- [ ] Tidak ada path lokal absolut (`C:\Users\...`) yang di-hardcode di kode baru.
- [ ] Kode Arduino/OpenCM berhasil dikompilasi tanpa error (jika mengubah `.ino`).
- [ ] Jika melibatkan pergerakan robot fisik, posisi awal (`posready`/`PrevGoalPos`) dan pemetaan ID servo (Protocol 1.0 vs 2.0) sudah diperiksa.
- [ ] `README.md` / `CHANGELOG.md` sudah diperbarui bila diperlukan.
