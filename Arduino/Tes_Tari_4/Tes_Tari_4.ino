
#include <stdint.h> // <-- TAMBAHKAN BARIS INI
// Menyertakan pustaka untuk motor servo Dynamixel
#include <Dynamixel.h>

// Mendefinisikan bus serial yang digunakan (asumsi sama dengan program asli)
#define DXL_BUS_SERIAL1 1

// Tentukan ID servo yang ingin dikontrol
int servo1 = 21;
int servo2 = 25;

int16_t r_pwmy; 
int16_t l_pwmy;

// Pin Motor Kanan (X)
int16_t r_pwmx;
int16_t l_pwmx;

// Pin Motor Belakang (Z)
int16_t r_pwmz;
int16_t l_pwmz;


int16_t servo_1;
int16_t servo_2;

int helper_pin;

// Buat objek Dynamixel. Kita hanya butuh satu karena targetnya spesifik.
Dynamixel Dxl(DXL_BUS_SERIAL1);

void setup() {
  SerialUSB.begin();   
  // Memulai komunikasi Dynamixel dengan baudrate 1Mbps (pilihan 3)
  Dxl.begin(3);
  
  // PENTING: Atur protokol komunikasi ke Tipe 2 untuk servo ID 22 (XL-320)
  Dxl.setPacketType(DXL_PACKET_TYPE2);

  // Atur mode servo ke mode posisi (joint mode)
  Dxl.jointMode(servo1);
  Dxl.jointMode(servo2);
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
  Dxl.goalPosition(servo2, 850);  
//  delay(1500); // Tunggu 1.5 detik
  if (SerialUSB.available() >= 18) {
    r_pwmy = (SerialUSB.read() << 8) | SerialUSB.read();
    l_pwmy = (SerialUSB.read() << 8) | SerialUSB.read();
    
    r_pwmx = (SerialUSB.read() << 8) | SerialUSB.read();
    l_pwmx = (SerialUSB.read() << 8) | SerialUSB.read();
    
    r_pwmz = (SerialUSB.read() << 8) | SerialUSB.read();
    l_pwmz = (SerialUSB.read() << 8) | SerialUSB.read();

    servo_1 = (SerialUSB.read() << 8) | SerialUSB.read();
    servo_2 = (SerialUSB.read() << 8) | SerialUSB.read();

    helper_pin = (SerialUSB.read() << 8) | SerialUSB.read();
    
    // ================= KODE BARU UNTUK PEMETAAN =================
    // Petakan nilai servo_1 dari rentang 30-380 ke rentang 300-800
    int posisiServoTerpetakan = map(servo_1, 30, 380, 300, 800);
    int posisiServoTerpetakan2 = map(servo_2, 30, 380, 550, 850);
    // ==========================================================
    

    // Gunakan nilai yang sudah dipetakan untuk menggerakkan servo
    Dxl.goalPosition(servo1, posisiServoTerpetakan);
    Dxl.goalPosition(servo2, posisiServoTerpetakan2);    

//    Dxl.goalPosition(servoID, servo_1);
  }
}
