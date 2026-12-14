// #define DXL_BUS_SERIAL1 1
// Dynamixel Dxl(DXL_BUS_SERIAL1);

// int servoID = 24;  // ID servo XL-320
// int idAX = 16;
// int idAX1 = 17;
// int idMX = 18;
// int idMX1 = 19;


// void setup() {
//   SerialUSB.begin();
//   delay(1000);

//   SerialUSB.println("=== Pembacaan Derajat Servo XL-320 ===");

//   Dxl.begin(3);   // 1 Mbps (sesuai default XL-320)
//   Dxl.writeByte(servoID, 24, 0);  // Torque OFF untuk XL-320
  
//     // --------- MATIKAN TORQUE SEMUA SERVO ----------
//   Dxl.writeByte(idAX, 24, 0);  // AX-18A
//   Dxl.writeByte(idMX, 24, 0);  // MX-28
//   Dxl.writeByte(idAX1, 24, 0);  // AX-18A
//   Dxl.writeByte(idMX1, 24, 0);  // MX-28

//   delay(500);
// }

// void loop() {
//   bacaPosisiServo();
//   delay(1000);
// }

// // =====================================================
// // Fungsi baca posisi XL-320
// // =====================================================
// void bacaPosisiServo() {
//   int posisi = Dxl.readWord(servoID, 37);  // 37 = Present Position XL-320

//   if (posisi >= 0 && posisi <= 1023) {
//     // Konversi ke derajat (0–300 derajat)
//     float derajat = (posisi / 1023.0) * 300.0;

//     SerialUSB.print("ID ");
//     SerialUSB.print(servoID);
//     SerialUSB.print(" -> Posisi: ");
//     SerialUSB.print(posisi);
//     SerialUSB.print(" | Derajat: ");
//     SerialUSB.println(derajat, 2);
//   } else {
//     SerialUSB.print("Gagal membaca posisi servo ID ");
//     SerialUSB.println(servoID);
//   }
// }
