  void setup() {
    SerialUSB.begin();
    delay(1000);
  
    Dxl1.begin(3);   // 1 Mbps (sesuai default XL-320)
    Dxl1.setPacketType(DXL_PACKET_TYPE2); //xl 
  
    Dxl2.begin(3);   // 1 Mbps (sesuai default XL-320)
    Dxl2.setPacketType(DXL_PACKET_TYPE1); // ax + mx
  
    for (int i = 0; i < jumlahServo; i++) {
      if (i < 16 ){
        Dxl2.jointMode(ID[i]);
        Dxl2.maxTorque(ID[i],1023); // it has maxtorque for weak movement
        // Dxl2.writeWord(ID[i], 104, 0); 
      } 
  
      else{ 
        Dxl1.jointMode(ID[i]);
        // Dxl1.writeWord(ID[i], 32, 900); 
  
  
      }
    }
    delay(100);
  
    // TAMBAHAN: Inisialisasi posisi awal agar tidak menyentak dari 0
    for(int i=0; i<29; i++){
        PrevGoalPos[i] =  angkatkaki[0][i];
    }
  
    // Tambahkan (word*) di depan variabel array
    MotionPagePlay((word*) angkatkaki[0], 2000, 0);//Penanda1
  
    // --- BAGIAN INI YANG AKAN DIUBAH OLEH PYTHON ---
    // Cukup ganti 'hai' dengan nama gerakan lain (misal: hai2, hai3)
    SET_UJI_FRAME( angkatkaki);

    SerialUSB.println("Mulai pose uji...");
  }
  
  
  
  
  void loop() {
    // Loop ini sekarang menggunakan variabel 'jumlah_pose_uji' yang sudah benar
    for (int i = 0; i < jumlah_pose_uji; i++) { 
      // Tambahkan (word*) di sini juga
      MotionPagePlay((word*)Frame_Uji[i], 3000, 0);
    }
  
  }
