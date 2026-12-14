
#include <stdint.h> // <-- TAMBAHKAN BARIS INI
// Menyertakan pustaka untuk motor servo Dynamixel
#include <Dynamixel.h>

// Mendefinisikan bus serial yang digunakan (asumsi sama dengan program asli)
#define DXL_BUS_SERIAL1 1

// Tentukan ID servo yang ingin dikontrol
int servo1 = 21;
int servo2 = 25;
int servoLeher1 = 30;
int servoLeher3 = 31;
int servoLeher2 = 32;


int16_t LEHER1; 
int16_t LEHER2;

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
  Dxl.jointMode(servoLeher1);
  Dxl.jointMode(servoLeher2);
  Dxl.jointMode(servoLeher3);
  
  Dxl.writeWord(servoLeher1, 32, 800);
  Dxl.writeWord(servoLeher2, 32, 800);
  Dxl.writeWord(servoLeher3, 32, 800);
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
Dxl.goalPosition(servoLeher1, 200);
delay(500);
Dxl.goalPosition(servoLeher1, 0);
delay(500);
//  Dxl.goalPosition(servoLeher2, 512);
//    Dxl.goalPosition(servoLeher2, 400); // titik terendah leher tunduk 
//    Dxl.goalPosition(servoLeher2, 340); // titik trtinggi leher cengak 
//  Dxl.goalPosition(servoLeher3, 610); // titik terendah leher tunduk 
//  Dxl.goalPosition(servoLeher3, 340); // titik trtinggi leher cengak 
//  delay(1500); // Tunggu 1.5 detik
  if (SerialUSB.available() >= 18) {
    LEHER1 = (SerialUSB.read() << 8) | SerialUSB.read();
    LEHER2 = (SerialUSB.read() << 8) | SerialUSB.read();
    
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
    int posisiServoTerpetakan2 = map(servo_2, 0, 180, 550, 850);
    int posisiServoLeher1 = map(LEHER1, 0, 180, 200, 750);
    int posisiServoLeher2 = map(LEHER2, 0, 180, 400, 600);
    // ==========================================================
    

    // Gunakan nilai yang sudah dipetakan untuk menggerakkan servo
    Dxl.goalPosition(servo1, posisiServoTerpetakan);
    Dxl.goalPosition(servo2, posisiServoTerpetakan2);    
    Dxl.goalPosition(servoLeher1, posisiServoLeher1);
    Dxl.goalPosition(servoLeher2, posisiServoLeher2);
    
//    Dxl.goalPosition(servoID, servo_1);
  }
}
