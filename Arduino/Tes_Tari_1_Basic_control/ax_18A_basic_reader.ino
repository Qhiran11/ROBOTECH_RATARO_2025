// /*
//   Kode Revisi Final untuk OpenCM IDE
//   Tujuan: Fokus hanya pada 1 servo.
//   Mematikan torsi dan membaca posisi dari servo tersebut.
// */

// // Mendefinisikan port yang digunakan untuk servo
// #define DXL_BUS_SERIAL3 1

// // Membuat object Dynamixel untuk berkomunikasi melalui port SERIAL3
// Dynamixel Dxl(DXL_BUS_SERIAL3);

// // Alamat register di dalam memori servo AX-18A
// #define ADDR_TORQUE_ENABLE 24 // Alamat untuk On/Off Torsi
// #define ADDR_PRESENT_POSITION 36 // Alamat untuk membaca posisi

// // ================== PENGATURAN UTAMA ==================
// // Ubah angka '1' ini ke ID servo yang ingin Anda baca
// #define ID_SERVO 1 
// // ======================================================
// int posisiServo = 0;
// void setup() {
//   // Menggunakan SerialUSB untuk komunikasi dengan laptop
//   SerialUSB.begin(); 

//   // Mengatur baudrate Dynamixel ke 1Mbps (index 3)
//   Dxl.begin(3);
//   // Mengatur tipe paket untuk servo AX-series (Protocol 1.0)
//   Dxl.setPacketType(DXL_PACKET_TYPE1);

//   // Matikan torsi HANYA PADA servo yang kita targetkan
//   SerialUSB.print("Mematikan torsi servo ID: ");
//   SerialUSB.println(ID_SERVO);

//   // Kirim nilai 0 (OFF) ke alamat Torque Enable (24)
//    Dxl.writeByte(ID_SERVO, ADDR_TORQUE_ENABLE, 0); 

//   SerialUSB.println("Servo sekarang lemas. Silakan gerakkan dengan tangan.");
//   SerialUSB.print("Mulai membaca posisi servo ID ");
//   SerialUSB.println(ID_SERVO);
// }

// void loop() {
  

//   // 1. Baca posisi dari servo yang ID-nya sudah ditentukan
//   posisiServo = Dxl.readWord(ID_SERVO, ADDR_PRESENT_POSITION);

//   // 2. Tampilkan hasilnya ke Serial Monitor
//   SerialUSB.print("Posisi Servo: ");
//   SerialUSB.println(posisiServo);

//   // Beri jeda sedikit
//   delay(500);
// }