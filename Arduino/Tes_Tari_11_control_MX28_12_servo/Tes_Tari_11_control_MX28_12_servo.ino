#define DXL_BUS_SERIAL1 1 // Mendefinisikan bus serial yang digunakan (asumsi sama dengan program asli)
Dynamixel Dxl(DXL_BUS_SERIAL1);// Buat objek Dynamixel. Kita hanya butuh satu karena targetnya spesifik.

int servoID[] = {5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16};
int nilaiDerajat [] = {2100, 2081, 2074, 2016, 3271, 865,  1263, 2741, 2465, 1554, 2040, 2048};

int jumlahServo = sizeof(servoID) / sizeof(servoID[0]);
  
void setup() {

  Dxl.begin(3);   // Memulai komunikasi Dynamixel dengan baudrate 1Mbps (pilihan 3)

  Dxl.setPacketType(DXL_PACKET_TYPE1); // PENTING: Atur protokol komunikasi ke Tipe 1 untuk servo ID 22 (AX)
  
  for (int i = 0; i < jumlahServo; i ++){
    Dxl.jointMode(servoID[i]); // Atur mode servo ke mode posisi (joint mode)
    Dxl.writeWord(servoID[i], 104, 0); 
  }
  
}

void loop() {

  for (int id = 0; id < jumlahServo ; id++) {
    int posisi = Dxl.readWord(servoID[id], 36);
    Dxl.goalPosition(servoID[id], nilaiDerajat [id]);
    delay(500);
  }
}
