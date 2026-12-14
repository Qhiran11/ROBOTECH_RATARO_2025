// #include <Dynamixel2Arduino.h>

// // --- KONFIGURASI PENTING ---
// // Jika pakai OpenCR, port servo biasanya Serial3.
// // Jika pakai Arduino Mega/Due + Shield, biasanya Serial1.
// // Pastikan ini benar. Saya ikuti kode Anda pakai Serial1.
// #define DXL_SERIAL   Serial3 
// #define DEBUG_SERIAL Serial
// const int DXL_DIR_PIN = -1; // -1 untuk OpenCR/Auto direction

// // Cukup SATU object untuk mengontrol semua
// Dynamixel2Arduino dxl(DXL_SERIAL, DXL_DIR_PIN);

// int servoBadanIdFull [] = {1, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32};

// void setup() {
//   DEBUG_SERIAL.begin(115200);
//   delay(1000); // Tunggu Serial Monitor siap

//   DEBUG_SERIAL.println("=== Pembacaan Derajat Servo ===");

//   // 1. Mulai komunikasi dengan Baudrate 1 Mbps (Standar XL-320 & AX/MX)
//   dxl.begin(1000000); 
  
//   // 2. Scan agar library mengenali model servo (Penting!)
//   dxl.scan();

//   // 3. Matikan Torque
//   for (int i = 0; i < 17; i++) {
//     int id = servoBadanIdFull[i];

//     if (i < 4) {
//       // --- PROTOKOL 1.0 (AX/MX) ---
//       dxl.setPortProtocolVersion(1.0);
//       dxl.writeControlTableItem(ControlTableItem::TORQUE_ENABLE, id, 0);
//     } 
//     else {
//       // --- PROTOKOL 2.0 (XL-320) ---
//       dxl.setPortProtocolVersion(2.0);
//       dxl.writeControlTableItem(ControlTableItem::TORQUE_ENABLE, id, 0);
//     }
//   }
//   delay(500);
// }

// void loop() {
//   bacaPosisiServo();
// }

// void bacaPosisiServo() {
//   int posisi = 0;

//   for (int i = 0; i < 17; i++) {
//     int id = servoBadanIdFull[i];

//     // Ganti protokol SEBELUM membaca
//     if (i < 4) {
//       // AX/MX (ID 1, 17, 18, 19)
//       dxl.setPortProtocolVersion(1.0);
//     } else {
//       // XL-320 (Sisa ID)
//       dxl.setPortProtocolVersion(2.0);
//     }

//     // Baca Posisi
//     posisi = dxl.readControlTableItem(ControlTableItem::PRESENT_POSITION, id);
//     // posisi = dxl.getPresentPosition (id);

//     // Debugging: Cek apakah gagal baca (biasanya return 0 terus menerus bisa berarti timeout)
//     // Tapi nilai 0 juga bisa berarti posisi 0 derajat.
    
//     DEBUG_SERIAL.print(posisi);

//     if (i < 16) DEBUG_SERIAL.print(", ");
//   }
//   DEBUG_SERIAL.println();
//   delay(50);
// }