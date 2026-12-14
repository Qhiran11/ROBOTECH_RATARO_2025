/*

    __          __  ______   _         _____    ____    __  __   ______ 
    \ \        / / |  ____| | |       / ____|  / __ \  |  \/  | |  ____|
     \ \  /\  / /  | |__    | |      | |      | |  | | | \  / | | |__   
      \ \/  \/ /   |  __|   | |      | |      | |  | | | |\/| | |  __|  
       \  /\  /    | |____  | |____  | |____  | |__| | | |  | | | |____ 
        \/  \/     |______| |______|  \_____|  \____/  |_|  |_| |______|
                                                                     
                                                                     
============================= WELCOME WHO EVER YOU ARE  (^_^) ===========================================
======= RATARO GAMES 
======= By the IRIS division, ROBOTEHC TADULAKO 2025
==> Ttd Ketua Divisi IRIS 2025 ~Qhiran~

=========> Silahkan Baca Komentar Dengan Seksama untuk penjelasan setiap baris Kode <=========================

*/

#include <stdint.h> // ==> Digunakan untuk mendefinisikan variabel dengan tipe "int16_t"
#include <Dynamixel.h>

#define DXL_BUS_SERIAL1 1 // Mendefinisikan bus serial yang digunakan (asumsi sama dengan program asli)
Dynamixel Dxl(DXL_BUS_SERIAL1);// Buat objek Dynamixel. Kita hanya butuh satu karena targetnya spesifik.
Dynamixel Dxl2(DXL_BUS_SERIAL1);// Buat objek Dynamixel. Kita hanya butuh satu karena targetnya spesifik.


int servoPinggang1 = 16; // Tentukan ID servo yang ingin dikontrol
int servoPinggang2 = 17; // Tentukan ID servo yang ingin dikontrol
int servoBahuKiri = 18;
int servoBahuKanan = 19;


//=============ID Servo ===================
int servoLeher1 = 30; // ==> Servo Leher Untuk Berputar
int servoLeher3 = 31; // ==> Servo Leher Untuk Kepala Miring
int servoLeher2 = 32; // ==> Servo Leher Untuk mengangguk

int servo1 = 21; // ==> Servo Bahu kanan
int servo2 = 25; // ==> Servo Siku kanan
int servoTangan1 = 29; // ==> Servo Pergekangan tangan kanan

int kiribahu = 20;  // ==> Servo Bahu kiri
int kirisiku = 24; // ==> Servo Siku kiri
int kirigelangtangan = 28;  // ==> Servo Pergelangan tangan kiri

//================================
int16_t servo[16]; // ==> Array untuk menyimpan derajat yang di kirim dari komputer 
//================================



void setup() {
  SerialUSB.begin(); // ==> Inisialisasi Komunukasi Serial Agar Mikrokontroller OpenCM9.04 dapat berkomunikasi dengan laptop melalui serial
/////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
  Dxl2.begin(3);
  Dxl2.setPacketType(DXL_PACKET_TYPE1); // PENTING: Atur protokol komunikasi ke Tipe 1 untuk servo ID 22 (AX)
  Dxl2.jointMode(servoPinggang1); // Atur mode servo ke mode posisi (joint mode)
  Dxl2.jointMode(servoPinggang2); // Atur mode servo ke mode posisi (joint mode)
  Dxl2.jointMode(servoBahuKiri); // Atur mode servo ke mode posisi (joint mode)
  Dxl2.jointMode(servoBahuKanan); // Atur mode servo ke mode posisi (joint mode)
  Dxl2.writeWord(servoPinggang1, 104, 0); 
  Dxl2.writeWord(servoPinggang2, 104, 0);
  Dxl2.writeWord(servoBahuKiri, 104, 0); 
  Dxl2.writeWord(servoBahuKanan, 104, 0); 
  

  /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
  
    
  Dxl.begin(3);
  Dxl.setPacketType(DXL_PACKET_TYPE2); // ==> Insialisasi Jensi servo yang di gunakan, dalam hal ini "Servo XL-320"
  Dxl.jointMode(servo1);
  Dxl.jointMode(servo2);
  Dxl.jointMode(servoLeher1);
  Dxl.jointMode(servoLeher2);
  Dxl.jointMode(servoLeher3);
  Dxl.jointMode(servoTangan1);
  
  Dxl.jointMode(kiribahu);
  Dxl.jointMode(kirisiku);
  Dxl.jointMode(kirigelangtangan);
  
  // ============Atur Kecepatan servo =========== (saat ini rata rata di atur ke 900)
  Dxl.writeWord(servoLeher1, 32, 900);
  Dxl.writeWord(servoLeher2, 32, 900);
  Dxl.writeWord(servoLeher3, 32, 900);
  Dxl.writeWord(servoTangan1, 32, 900);

  Dxl.writeWord(kiribahu, 32, 900);
  Dxl.writeWord(kirisiku, 32, 900);
  Dxl.writeWord(kirigelangtangan, 32, 900);  
  // ================================================
  Dxl2.goalPosition(servoPinggang1, 2060);
  Dxl2.goalPosition(servoPinggang2, 512);  
  Dxl2.goalPosition(servoBahuKiri, 812);
  Dxl2.goalPosition(servoBahuKanan, 200);  
}

void loop() {
  
  if (SerialUSB.available() >= 32) { // ==> proses membaca data dari komnikasi serial dalam hal ini LAPTOP
    // ===============Loop untuk menyimpan semua data dari laptop ke dalam array tadi ================
    for (int i = 0; i < 16; i++) {
      servo[i] = (SerialUSB.read() << 8) | SerialUSB.read(); // ==> proses menyimpan data ke array
    }
    // ============================================================
    
    // ================= KODE BARU UNTUK PEMETAAN =================
    // ==> Petakan nilai derajat servo dari rentang yang sudah di tentukan ke rentang yang sudah di tentukan
    int posisiServoTerpetakan = map(servo[6], 30, 130, 300, 800);
    int posisiServoTerpetakan2 = map(servo[7], 0, 80, 550, 850);
    int posisiServoLeher1 = map(servo[0], 0, 180, 200, 750);
    int posisiServoLeher2 = map(servo[1], 0, 180, 400, 530);
    int posisiServoLeher3 = map(servo[1], 0, 180, 400, 530);
    int posisiservoTangan1 = map(servo[5], 130, 170, 210, 610);
    
    int ServoKiriBahu = map(servo[8], 30, 130, 800, 300);
    int ServoKiriSiku = map(servo[9], 0, 80, 550, 0);
    int ServoKiriPergelangan = map(servo[10], 130, 170, 210, 610);
    // ==========================================================
    

    // ===> Gunakan nilai yang sudah dipetakan untuk MENGGERAKKAN SERVO DAN ROBOT
    Dxl.goalPosition(servo1, posisiServoTerpetakan);// ==> Bahu Kanan Robot
    Dxl.goalPosition(servo2, posisiServoTerpetakan2);// ==> Siku Kanan Robot
    Dxl.goalPosition(servoLeher1, posisiServoLeher1);// ==> Putaran Leher Robot
    Dxl.goalPosition(servoLeher2, posisiServoLeher2);// ==> Leher Robot Mengangguk 
    Dxl.goalPosition(servoTangan1, posisiservoTangan1);// ==> Pergelangan tangan kanan robot
    Dxl.goalPosition(kiribahu, ServoKiriBahu);// ==> Bahu Kiri Robot
    Dxl.goalPosition(kirisiku,ServoKiriSiku);// ==> Bahu Kanan Robot
    Dxl.goalPosition(kirigelangtangan, ServoKiriPergelangan);// ==> Pergelangan tangan kiri Robot
  }
  
  
}
