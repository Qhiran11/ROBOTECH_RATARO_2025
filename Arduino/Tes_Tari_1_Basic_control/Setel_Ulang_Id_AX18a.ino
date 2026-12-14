/*
   Program Mengubah ID Servo Dynamixel AX-series
   ID saat ini : 16
   ID baru     : 1
*/

// Port Dynamixel di OpenCM9.04
#define DXL_BUS_SERIAL3 1
Dynamixel Dxl(DXL_BUS_SERIAL3);

// Alamat register Dynamixel AX-series
#define ADDR_TORQUE_ENABLE     24
#define ADDR_ID                3     // Alamat untuk ID baru

// ID lama servo
#define OLD_ID 16
// ID baru yang diinginkan
#define NEW_ID 1

void setup() {
  SerialUSB.begin();

  Dxl.begin(3);                      // Baudrate index 3 = 1 Mbps
  Dxl.setPacketType(DXL_PACKET_TYPE1);

  SerialUSB.println("=== UBAH ID SERVO AX ===");

  // Matikan torsi dulu
  SerialUSB.println("Mematikan torsi...");
  Dxl.writeByte(OLD_ID, ADDR_TORQUE_ENABLE, 0);
  delay(100);

  // Tulis ID baru
  SerialUSB.print("Mengubah ID ");
  SerialUSB.print(OLD_ID);
  SerialUSB.print(" menjadi ");
  SerialUSB.println(NEW_ID);

  Dxl.writeByte(OLD_ID, ADDR_ID, NEW_ID);
  delay(100);

  SerialUSB.println("ID telah diganti!");
  SerialUSB.println("Tes: membaca posisi dari ID baru...");

  // Coba baca posisi dari ID baru
  int pos = Dxl.readWord(NEW_ID, 36);

  SerialUSB.print("Posisi dari ID baru: ");
  SerialUSB.println(pos);
}

void loop() {
  // Tidak ada loop, program selesai di setup()
}
