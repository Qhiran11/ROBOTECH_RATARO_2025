// #define DXL_BUS_SERIAL1 1 // Mendefinisikan bus serial yang digunakan (asumsi sama dengan program asli)
// Dynamixel Dxl(DXL_BUS_SERIAL1);// Buat objek Dynamixel. Kita hanya butuh satu karena targetnya spesifik.

// int servoID = 18; // Tentukan ID servo yang ingin dikontrol
  
// void setup() {

//   Dxl.begin(3);   // Memulai komunikasi Dynamixel dengan baudrate 1Mbps (pilihan 3)

//   Dxl.setPacketType(DXL_PACKET_TYPE1); // PENTING: Atur protokol komunikasi ke Tipe 1 untuk servo ID 22 (AX)
  
//   Dxl.jointMode(servoID); // Atur mode servo ke mode posisi (joint mode)
//   Dxl.writeWord(servoID, 104, 0); 
  
// }

// void loop() {
//   Dxl.goalPosition(servoID, 0);
//   delay(500); // Tunggu 1.5 detik


//   // Dxl.goalPosition(servoID, 560);
//     // delay(500); // Tunggu 1.5 detik
// }
