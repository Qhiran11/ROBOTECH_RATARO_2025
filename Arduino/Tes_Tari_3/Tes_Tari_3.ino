

// Menyertakan pustaka untuk motor servo Dynamixel
#include <Dynamixel.h>

// Mendefinisikan bus serial yang digunakan (asumsi sama dengan program asli)
#define DXL_BUS_SERIAL1 1

// Tentukan ID servo yang ingin dikontrol
int servo = 16;


// Buat objek Dynamixel. Kita hanya butuh satu karena targetnya spesifik.
Dynamixel Dxl(DXL_BUS_SERIAL1);

void setup() {
  SerialUSB.begin();   
  // Memulai komunikasi Dynamixel dengan baudrate 1Mbps (pilihan 3)
  Dxl.begin(3);
  
  // PENTING: Atur protokol komunikasi ke Tipe 2 untuk servo ID 22 (XL-320)
  Dxl.setPacketType(DXL_PACKET_TYPE1);

  // Atur mode servo ke mode posisi (joint mode)
  Dxl.jointMode(servo);
//  Dxl.writeWord(servo1, 104, 0); 
//  Dxl.writeWord(servo1, 104, 0); 
  
}

void loop() {
//  // Perintahkan servo ID 22 untuk bergerak ke posisi 400
//  // Ini adalah padanan dari "servo.write()"
//  Dxl.goalPosition(servoID, 0);
//  delay(1500); // Tunggu 1.5 detik
//
//  // Perintahkan servo ID 22 untuk bergerak ke posisi 600
 /// minimal tangan turun = 300
 // maximal tangan naik = 800
  Dxl.goalPosition(servo, 2016);  
//  delay(1500); // Tunggu 1.5 detik

}
