void MotionPagePlay(word * wGoalPos, word wTimeMill, word wPauseTime)
{
  if (wPauseTime > 0) delay(wPauseTime);
  
  // Hitung jumlah langkah (menggunakan 17ms atau angka lain sesuai kebutuhan)
  word wNumOfStep = wTimeMill / 29; 
  word wCount;
  int i = 0;
  int j = 1;

  for (wCount = 0; wCount < wNumOfStep; wCount++)
  {
    // 1. Kalkulasi Interpolasi Gerakan
    for (i = 0; i < 29; i++)
    {
      if(wGoalPos[i] > PrevGoalPos[i])
        GoalPos[i] = PrevGoalPos[i] + (wGoalPos[i] - PrevGoalPos[i]) * wCount / wNumOfStep;
      else
        GoalPos[i] = PrevGoalPos[i] - (PrevGoalPos[i] - wGoalPos[i]) * wCount / wNumOfStep;
    }

    // 2. Mapping Data ke SyncPage (PERBAIKAN LOGIKA DISINI)
    i = 0; // Reset index data GoalPos

    // PERBAIKAN: Isi SyncPage2 DULUAN (karena SyncPage2 berisi ID[0] s.d ID[3])
    // SyncPage2 memiliki 16 servo (48 byte data: 16 servo * 3 byte)
    for(j = 1; j <= 48; j+=3){
      SyncPage2[j] = GoalPos[i];
      i++;
    }

    // PERBAIKAN: Baru isi SyncPage1 (karena SyncPage1 berisi ID[4] s.d ID[16])
    // SyncPage1 memiliki 13 servo (39 byte data: 13 servo * 3 byte)
    for(j = 1; j <= 39; j+=3){
      SyncPage1[j] = GoalPos[i];
      i++;
    }

    // 3. Eksekusi Gerakan (PERBAIKAN PROTOKOL DISINI)
    // Pastikan PacketType diset sebelum kirim
    Dxl2.setPacketType(DXL_PACKET_TYPE1); // Untuk MX/AX (ID 1-19)
    Dxl1.setPacketType(DXL_PACKET_TYPE2); // Untuk XL-320 (ID 20+)
    
    // PERBAIKAN: Dxl2 kirim SyncPage2, Dxl1 kirim SyncPage1
    // SyncPage2 isinya ID 1,17,18,19 -> Milik Dxl2
    Dxl2.syncWrite(30, 2, SyncPage2, 48); 
    
    // SyncPage1 isinya ID 20+ -> Milik Dxl1
    Dxl1.syncWrite(30, 2, SyncPage1, 39); 
  }

  // Simpan posisi terakhir untuk gerakan selanjutnya
  for (i = 0; i < 29; i++)
  {
    PrevGoalPos[i] = wGoalPos[i];
  }
}