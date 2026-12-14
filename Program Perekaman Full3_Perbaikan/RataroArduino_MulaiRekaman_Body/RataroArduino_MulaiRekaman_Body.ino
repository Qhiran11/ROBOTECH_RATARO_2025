Dynamixel Dxl1(1); // servo xl
Dynamixel Dxl2(1); // servo xl


int servoID = 24;  // ID servo XL-320
int idAX1 = 1;  //pinggang 1
int idAX2 = 17; //pinggang 2
int idMX_kiri = 18;   //bahu kiri
int idMX_kanan = 19;  // bahu kanan
int servoXLID [] = {20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32};
//                         0   1   2   3   4   5  6   7    8   9  10  11  12  13  14  15  16  
int servoBadanIdFull [] = {1, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32};

//tangan kanan
// int servoXLID [] = {21, 23, 25, 27, 29};

//tangan kiri
//int servoXLID [] = {20, 22, 24, 26, 28};

//leher dan kepala
//int servoXLID [] = {29, 30, 31};


void setup() {  
  SerialUSB.begin();
  delay(1000);

  SerialUSB.println("=== Pembacaan Derajat Servo XL-320 ===");

  Dxl1.begin(3);   // 1 Mbps (sesuai default XL-320)
  Dxl1.setPacketType(DXL_PACKET_TYPE2); //xl 

  Dxl2.begin(3);   // 1 Mbps (sesuai default XL-320)
  Dxl2.setPacketType(DXL_PACKET_TYPE1); // ax + mx

  for (int i = 0; i < (sizeof(servoBadanIdFull) / sizeof(servoBadanIdFull[0])); i++) {
    if (i < 4 ) Dxl2.writeByte(servoBadanIdFull[i], 24, 0);
    else Dxl1.writeByte(servoBadanIdFull[i], 24, 0);
  }
  delay(500);
  SerialUSB.println("Mulai pembacaan posisi servo...");
}

void loop() {
  bacaPosisiServo();
}

// =====================================================
// Fungsi baca posisi XL-320
// =====================================================
void bacaPosisiServo() {
  int posisi = 0;
  for (int i = 0; i < (sizeof(servoBadanIdFull) / sizeof(servoBadanIdFull[0])); i++) {
    if (i < 4 )posisi = Dxl2.readWord(servoBadanIdFull[i], 36);
    else posisi = Dxl1.readWord(servoBadanIdFull[i], 37);  // 37 = Present Position XL-320
    SerialUSB.print(posisi); 
    if (i < ((sizeof(servoBadanIdFull) / sizeof(servoBadanIdFull[0])) - 1)) {// Jika bukan servo terakhir, kirim koma
      SerialUSB.print(", ");
    }
  }
  SerialUSB.println("");
  delay(50);
}


void bacaPosisiServo2() {
  int posisi = 0;
  for (int i = 0; i < (sizeof(servoBadanIdFull) / sizeof(servoBadanIdFull[0])); i++) {
    posisi = i;
    SerialUSB.print(posisi); 
    if (i < ((sizeof(servoBadanIdFull) / sizeof(servoBadanIdFull[0])) - 1)) {// Jika bukan servo terakhir, kirim koma
      SerialUSB.print(", ");
    }
  }
  SerialUSB.println("");
  delay(50);


  for (int i = 0; i < (sizeof(servoBadanIdFull) / sizeof(servoBadanIdFull[0])); i++) {
    posisi -= 3;
    SerialUSB.print(posisi); 
    if (i < ((sizeof(servoBadanIdFull) / sizeof(servoBadanIdFull[0])) - 1)) {// Jika bukan servo terakhir, kirim koma
      SerialUSB.print(", ");
    }
  }
  SerialUSB.println("");
  delay(50);
}
