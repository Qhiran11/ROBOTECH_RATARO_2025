void setup() {
  SerialUSB.begin();
  delay(1000);

  Dxl1.begin(3);   // 1 Mbps (sesuai default XL-320)
  Dxl1.setPacketType(DXL_PACKET_TYPE2); //xl 

  Dxl2.begin(3);   // 1 Mbps (sesuai default XL-320)
  Dxl2.setPacketType(DXL_PACKET_TYPE1); // ax + mx

  for (int i = 0; i < jumlahServo; i++) {
    if (i < 4 ){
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
  for(int i=0; i<17; i++){
    PrevGoalPos[i] = hai[0][i]; 
  }

  MotionPagePlay(hai[0], 2000, 0);
}


void loop() {
  for (int i = 0; i < (sizeof(hai) / sizeof(hai[0])); i++) { // 2. Loop, baca, dan kirim data setiap servo
      MotionPagePlay(hai[i], 2000, 0);
  }

}







