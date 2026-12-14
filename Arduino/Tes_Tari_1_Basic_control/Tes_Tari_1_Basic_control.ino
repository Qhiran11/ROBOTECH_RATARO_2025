// #include <Dynamixel.h> // Menyertakan pustaka untuk motor servo Dynamixel
// #define DXL_BUS_SERIAL1 1// Mendefinisikan bus serial yang digunakan (asumsi sama dengan program asli)
// Dynamixel Dxl(DXL_BUS_SERIAL1);// Buat objek Dynamixel. Kita hanya butuh satu karena targetnya spesifik.



// int servoPinggang1 = 16; // Tentukan ID servo yang ingin dikontrol
// int servoPinggang2 = 17; // Tentukan ID servo yang ingin dikontrol


// //=============ID Servo ===================
// int servoLeher1 = 30; // ==> Servo Leher Untuk Berputar
// int servoLeher3 = 31; // ==> Servo Leher Untuk Kepala Miring
// int servoLeher2 = 32; // ==> Servo Leher Untuk mengangguk

// int servo1 = 21; // ==> Servo Bahu kanan
// int servo2 = 25; // ==> Servo Siku kanan
// int servoTangan1 = 29; // ==> Servo Pergekangan tangan kanan

// int kiribahu = 20;  // ==> Servo Bahu kiri
// int kirisiku = 24; // ==> Servo Siku kiri
// int kirigelangtangan = 28;  // ==> Servo Pergelangan tangan kiri

// // Tentukan ID servo yang ingin dikontrol
// int servoID = 25;
  
// void setup() {
//   // Memulai komunikasi Dynamixel dengan baudrate 1Mbps (pilihan 3)
//   Dxl.begin(3);
  
//   // PENTING: Atur protokol komunikasi ke Tipe 2 untuk servo ID 22 (XL-320)
//   // PENTING: Atur protokol komunikasi ke Tipe 1 untuk servo ID 22 (AX)
//   //  Dxl.setPacketType(DXL_PACKET_TYPE1);
//   Dxl.setPacketType(DXL_PACKET_TYPE2);

//   // Atur mode servo ke mode posisi (joint mode)
//   Dxl.jointMode(servoID);
//   Dxl.writeWord(servoID, 32, 900); 
  
// }

// void loop() {
//   // Perintahkan servo ID 22 untuk bergerak ke posisi 400
//   // Ini adalah padanan dari "servo.write()"
//   Dxl.goalPosition(servoID, 830);
//   delay(500); // Tunggu 1.5 detik

// //  // Perintahkan servo ID 22 untuk bergerak ke posisi 600
// //  Dxl.goalPosition(servoID, 180);
// //  delay(500); // Tunggu 1.5 detik
// }
