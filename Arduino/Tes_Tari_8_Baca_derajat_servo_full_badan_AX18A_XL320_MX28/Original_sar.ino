// /*
//   Kode Revisi Final untuk OpenCM IDE
//   Tujuan: Mematikan torsi dan membaca posisi servo.
//   Dihilangkan ketergantungan pada objek "String".
// */

// // Mendefinisikan port yang digunakan untuk servo
// #define DXL_BUS_SERIAL3 3

// // Membuat object Dynamixel untuk berkomunikasi melalui port SERIAL3
// Dynamixel Dxl(DXL_BUS_SERIAL3);

// // Alamat register di dalam memori servo AX-18A
// #define ADDR_TORQUE_ENABLE      24 // Alamat untuk On/Off Torsi
// #define ADDR_PRESENT_POSITION   36 // Alamat untuk membaca posisi

// // Definisikan berapa banyak servo yang kamu gunakan
// #define JUMLAH_SERVO 18 

// void setup() {
//   // Menggunakan SerialUSB untuk komunikasi dengan laptop
//   SerialUSB.begin(); 

//   // Mengatur baudrate Dynamixel ke 1Mbps (index 3)
//   Dxl.begin(3);
//   // Mengatur tipe paket untuk servo AX-series (Protocol 1.0)
//   Dxl.setPacketType(DXL_PACKET_TYPE1);

//   // Loop ke setiap servo dan matikan torsi-nya
//   SerialUSB.println("Mematikan torsi semua servo...");
//   for (int id = 1; id <= JUMLAH_SERVO; id++) {
//     // Kirim nilai 0 (OFF) ke alamat Torque Enable (24)
//     Dxl.writeByte(id, ADDR_TORQUE_ENABLE, 0); 
//   }
//   SerialUSB.println("Servo sekarang lemas. Silakan gerakkan dengan tangan.");
//   SerialUSB.println("Mulai membaca posisi servo...");
// }

// void loop() {
//   int posisiServo = 0;

//   // =================== BAGIAN YANG DIUBAH ===================
//   // Hapus semua yang berhubungan dengan "String dataUntukDikirim"
//   // Sekarang kita kirim datanya potong demi potong.

//   // 1. Kirim karakter pembuka
//   SerialUSB.print("int maju[SERVO_COUNT] = {");

//   // 2. Loop, baca, dan kirim data setiap servo
//   for (int id = 1; id <= JUMLAH_SERVO; id++) {
//     posisiServo = Dxl.readWord(id, ADDR_PRESENT_POSITION);
//     SerialUSB.print(posisiServo); // Kirim angkanya

//     // Jika bukan servo terakhir, kirim koma
//     if (id < JUMLAH_SERVO) {
//       SerialUSB.print(",");
//     }
//   }  

//   // 3. Kirim karakter penutup dan ganti baris
//   SerialUSB.println("};");
//   SerialUSB.print("                         ");
//   for (int id = 1; id <= JUMLAH_SERVO; id++) {
//     posisiServo = Dxl.readWord(id, ADDR_PRESENT_POSITION);
//     SerialUSB.print(id); // Kirim angkanya

//     // Jika bukan servo terakhir, kirim koma
//     if (id < JUMLAH_SERVO) {
//       if (id > 9){
//         SerialUSB.print("  ");  
//       }
//       else {SerialUSB.print("   ");}
//     }
//   }

//   // 3. Kirim karakter penutup dan ganti baris
//   SerialUSB.println(">");
//   // ==========================================================

//   // Beri jeda sedikit
//   delay(500);
// }
