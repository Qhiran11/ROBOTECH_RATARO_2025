#define DXL_BUS_SERIAL1 1
Dynamixel Dxl(DXL_BUS_SERIAL1);

int servoID = 24;  // ID servo XL-320
int idAX = 1;
int idAX1 = 17;
int idMX = 18;
int idMX1 = 19;
int servoXLID [] = {20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32};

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

  Dxl.begin(3);   // 1 Mbps (sesuai default XL-320)
  for (int i = 0; i < (sizeof(servoXLID) / sizeof(servoXLID[0])); i++) {
    Dxl.writeByte(servoXLID[i], 24, 0);
}
  
  
    // --------- MATIKAN TORQUE SEMUA SERVO ----------
  Dxl.writeByte(idAX, 24, 0);  // AX-18A
  Dxl.writeByte(idMX, 24, 0);  // MX-28
  Dxl.writeByte(idAX1, 24, 0);  // AX-18A
  Dxl.writeByte(idMX1, 24, 0);  // MX-28

  delay(500);
}

void loop() {
  bacaPosisiServo();
  delay(100);
}

// =====================================================
// Fungsi baca posisi XL-320
// =====================================================
void bacaPosisiServo() {
  int posisi = 0;
  for (int i = 0; i < (sizeof(servoXLID) / sizeof(servoXLID[0])); i++) {
    posisi = Dxl.readWord(servoXLID[i], 37);  // 37 = Present Position XL-320
  SerialUSB.print(posisi); 
    if (i < ((sizeof(servoXLID) / sizeof(servoXLID[0])) - 1)) {// Jika bukan servo terakhir, kirim koma
      SerialUSB.print(", ");
    }
  }
  SerialUSB.println("");
  delay(50);
}
