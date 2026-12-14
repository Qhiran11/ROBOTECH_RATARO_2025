// #define DXL_BUS_SERIAL1 1   // Bus serial yang digunakan
// Dynamixel Dxl(DXL_BUS_SERIAL1); // Objek komunikasi Dynamixel

// int servoID = 17; // ID servo MX-28 yang akan dikontrol

// void setup() {
//   SerialUSB.begin();   // Mulai komunikasi ke PC
//   delay(1000);
//   SerialUSB.println("=== Pembacaan Derajat Servo MX-28 ===");

//   Dxl.begin(3);        // Inisialisasi komunikasi Dynamixel (1 Mbps)
//   delay(500);
// }

// void loop() {
//   // Gerakkan servo ke dua posisi bergantian
// //  Dxl.goalPosition(servoID, 2060);
// //  delay(1000);
//   bacaPosisiServo();

// //  Dxl.goalPosition(servoID, 2560);
//   delay(1000);
// //  bacaPosisiServo();
// }

// // =====================================================
// // Fungsi untuk membaca posisi servo dan menampilkan derajat
// // =====================================================
// void bacaPosisiServo() {
//   int posisi = Dxl.readWord(servoID, 36);  // 36 = alamat Present Position (MX-28)
  
//   if (posisi >= 0 && posisi <= 4095) {
//     // Konversi nilai posisi ke derajat
//     float derajat = (posisi / 4095.0) * 360.0;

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
