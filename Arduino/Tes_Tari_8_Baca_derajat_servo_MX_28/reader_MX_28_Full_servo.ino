/*

    ██╗    ██╗   █████╗   ██████╗   ███╗   ██╗  ██╗  ███╗   ██╗   ██████╗   ██╗██╗██╗                                               
    ██║    ██║  ██╔══██╗  ██╔══██╗  ████╗  ██║  ██║  ████╗  ██║  ██╔════╝   ██║██║██║                                               
    ██║ █╗ ██║  ███████║  ██████╔╝  ██╔██╗ ██║  ██║  ██╔██╗ ██║  ██║  ███╗  ██║██║██║  
    ██║███╗██║  ██╔══██║  ██╔══██╗  ██║╚██╗██║  ██║  ██║╚██╗██║  ██║   ██║  ╚═╝╚═╝╚═╝                                               
    ╚███╔███╔╝  ██║  ██║  ██║  ██║  ██║ ╚████║  ██║  ██║ ╚████║  ╚██████╔╝  ██╗██╗██╗                                               
     ╚══╝╚══╝   ╚═╝  ╚═╝  ╚═╝  ╚═╝  ╚═╝  ╚═══╝  ╚═╝  ╚═╝  ╚═══╝   ╚═════╝   ╚═╝╚═╝╚═╝                                                                                



    PROGRAM INI DI KOMBINASIKAN DENGAN PROGRAM PYTHONNYA SENDIRI, UNTUK PEMBACAAN YANG LEBIH MAKSIMAL  !!!!

*/


// #define DXL_BUS_SERIAL1 1   // Bus serial yang digunakan
// Dynamixel Dxl(DXL_BUS_SERIAL1); // Objek komunikasi Dynamixel

// int servoID[] = {5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16};


// void setup() {
//   SerialUSB.begin();   // Mulai komunikasi ke PC
//   delay(1000);
//   SerialUSB.println("=== Pembacaan Derajat Servo MX-28 ===");
//   Dxl.begin(3);        // Inisialisasi komunikasi Dynamixel (1 Mbps)
//   delay(500);
// }

// void loop() {
//   int jumlahServo = sizeof(servoID) / sizeof(servoID[0]);

//   for (int id = 0; id < jumlahServo ; id++) {
//     int posisi = Dxl.readWord(servoID[id], 36);
//     SerialUSB.print(posisi); // Kirim angkanya

//     // Jika bukan servo terakhir, kirim koma
//     if (id < jumlahServo) {
//       SerialUSB.print(",");
//     }
//   }  

//   // 3. Kirim karakter penutup dan ganti baris
//   SerialUSB.println("");
//   delay(50);
  
// }
